"""Download today's store art of the top Roblox games, for local use.

``game-refs/`` is a snapshot. This module fetches the icons and thumbnails the
games show right now, from one of Roblox's own charts, into ``game-refs/live/``,
which Git ignores. Each run replaces that folder, so it never goes stale.

It reads only Roblox's public endpoints, needs no account, sends no cookie, and
refuses any host that is not listed below. It pauses between requests.
"""

from __future__ import annotations

import json
import re
import shutil
import time
import uuid
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from .media import FetchError, _looks_right, _open
from .sheet import contact_sheet

LIVE_DIR = "game-refs/live"
API_HOSTS = frozenset({"apis.roblox.com", "games.roblox.com", "thumbnails.roblox.com"})
IMAGE_HOSTS = frozenset({"tr.rbxcdn.com"})
SORTS = ("top-playing-now", "top-trending", "up-and-coming", "fun-with-friends", "top-revisited")
MAX_IMAGE_BYTES = 8 * 1024 * 1024
PAUSE = 0.4  # seconds between requests


@dataclass
class LiveGame:
    universe_id: int
    name: str
    slug: str = ""
    playing: int | None = None
    place_id: int | None = None
    has_video: bool = False
    icon: str = ""  # path relative to the library root, or ""
    thumbnails: list[str] = field(default_factory=list)


def slugify(name: str) -> str:
    """Lowercase ASCII with hyphens. Drops [UPDATE] tags and emoji."""
    name = re.sub(r"\[[^\]]*\]|\([^)]*\)", "", name)
    name = name.encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:40] or "game"


def _json(url: str) -> dict:
    with _open(url, API_HOSTS, timeout=30) as response:
        data = json.loads(response.read())
    time.sleep(PAUSE)
    return data


def chart(sort: str, limit: int) -> list[LiveGame]:
    if sort not in SORTS:
        raise FetchError(f"unknown chart '{sort}'. Use one of: {', '.join(SORTS)}")
    session = uuid.uuid4()
    data = _json(
        "https://apis.roblox.com/explore-api/v1/get-sort-content"
        f"?sessionId={session}&sortId={sort}&device=computer&country=all"
    )
    games = [LiveGame(int(g["universeId"]), str(g["name"])) for g in data.get("games", [])]
    if not games:
        raise FetchError(f"the chart '{sort}' came back empty")
    return games[:limit]


def _chunks(items: list[int], size: int):
    for start in range(0, len(items), size):
        yield ",".join(str(item) for item in items[start : start + size])


def fill_details(games: list[LiveGame]) -> None:
    by_id = {game.universe_id: game for game in games}
    for chunk in _chunks(list(by_id), 50):
        for record in _json(f"https://games.roblox.com/v1/games?universeIds={chunk}").get("data", []):
            game = by_id.get(record.get("id"))
            if game:
                game.name = record.get("name") or game.name
                game.playing = record.get("playing")
                game.place_id = record.get("rootPlaceId")
    for game in games:
        media = _json(f"https://games.roblox.com/v2/games/{game.universe_id}/media").get("data", [])
        game.has_video = any(item.get("assetType") == "GamePreviewVideo" for item in media)


def art_urls(ids: list[int], thumbs: int) -> tuple[dict[int, str], dict[int, list[str]]]:
    icons: dict[int, str] = {}
    covers: dict[int, list[str]] = {}
    for chunk in _chunks(ids, 50):
        data = _json(
            "https://thumbnails.roblox.com/v1/games/icons"
            f"?universeIds={chunk}&size=512x512&format=Png&isCircular=false"
        )
        for item in data.get("data", []):
            if item.get("state") == "Completed":
                icons[item["targetId"]] = item["imageUrl"]
    for chunk in _chunks(ids, 10):
        data = _json(
            "https://thumbnails.roblox.com/v1/games/multiget/thumbnails"
            f"?universeIds={chunk}&countPerUniverse={thumbs}&size=768x432&format=Png"
        )
        for item in data.get("data", []):
            covers[item["universeId"]] = [
                thumb["imageUrl"] for thumb in item.get("thumbnails", []) if thumb.get("state") == "Completed"
            ]
    return icons, covers


def save_image(url: str, target: Path) -> None:
    with _open(url, IMAGE_HOSTS, timeout=60) as response:
        data = response.read(MAX_IMAGE_BYTES + 1)
    if not data:
        raise FetchError(f"{target.name} came back empty")
    if len(data) > MAX_IMAGE_BYTES:
        raise FetchError(f"{target.name} is larger than {MAX_IMAGE_BYTES >> 20} MB")
    if not _looks_right(target.name, data[:16]):
        raise FetchError(f"{target.name} is not the kind of file it claims to be")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)


def _index(games: list[LiveGame], sort: str) -> str:
    rows = []
    for game in games:
        playing = f"{game.playing:,}" if isinstance(game.playing, int) else "?"
        page = f"https://www.roblox.com/games/{game.place_id}" if game.place_id else ""
        video = "yes" if game.has_video else "no"
        rows.append(f"| {game.name} | `{game.slug}` | {playing} | {len(game.thumbnails)} | {video} | {page} |")
    return (
        "# Live store art\n\n"
        f"Read on {date.today()} from Roblox's `{sort}` chart, in chart order. Made by `roblox-refs live`.\n"
        "Git ignores this folder. Each run replaces it. The art belongs to each game: study it, never reuse it.\n"
        "Look at `sheets/` first. Videos cannot be downloaded: open the game page to watch a video preview.\n\n"
        "| Game | Files | Playing | Thumbnails | Video preview | Page |\n"
        "| :--- | :--- | ---: | ---: | :--- | :--- |\n" + "\n".join(rows) + "\n"
    )


def fetch_live(root: Path, sort: str = "top-playing-now", limit: int = 30, thumbs: int = 4):
    """Replace game-refs/live with the chart's current art. Returns (games, failures)."""
    thumbs = min(max(thumbs, 1), 10)
    games = chart(sort, max(limit, 1))
    fill_details(games)
    icons, covers = art_urls([game.universe_id for game in games], thumbs)

    folder = root / LIVE_DIR
    if folder.exists():
        shutil.rmtree(folder)
    failures: list[str] = []
    used: set[str] = set()
    for game in games:
        slug = slugify(game.name)
        while slug in used:
            slug += "-2"
        used.add(slug)
        game.slug = slug
        jobs = []
        if game.universe_id in icons:
            jobs.append((icons[game.universe_id], f"icons/{slug}.png", True))
        for number, url in enumerate(covers.get(game.universe_id, []), 1):
            jobs.append((url, f"thumbnails/{slug}-{number}.png", False))
        for url, relative, is_icon in jobs:
            try:
                save_image(url, folder / relative)
            except (FetchError, OSError) as error:
                failures.append(f"{game.name}: {error}")
                continue
            path = f"{LIVE_DIR}/{relative}"
            if is_icon:
                game.icon = path
            else:
                game.thumbnails.append(path)

    sheets = folder / "sheets"
    sheets.mkdir(parents=True, exist_ok=True)
    icon_paths = [root / game.icon for game in games if game.icon]
    if icon_paths:
        (sheets / "icons.jpg").write_bytes(contact_sheet(icon_paths, columns=6, thumb=200))
    covers_first = [root / game.thumbnails[0] for game in games if game.thumbnails]
    for page, start in enumerate(range(0, len(covers_first), 12), 1):
        sheet = contact_sheet(covers_first[start : start + 12], columns=3, thumb=384)
        (sheets / f"thumbnails-{page}.jpg").write_bytes(sheet)
    (folder / "README.md").write_text(_index(games, sort), encoding="utf-8", newline="\n")
    return games, failures
