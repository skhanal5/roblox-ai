"""The live store art downloader, tested without the network."""

import io
import json

import pytest
from PIL import Image

from roblox_refs import live, media
from roblox_refs.cli import main


def png_bytes(colour=(200, 40, 40)):
    buffer = io.BytesIO()
    Image.new("RGB", (16, 16), colour).save(buffer, "PNG")
    return buffer.getvalue()


PNG = png_bytes()

CHART = {"games": [{"universeId": 1, "name": "[UPD] Egg Throw 🥚"}, {"universeId": 2, "name": "Fish Life"}]}
DETAILS = {
    "data": [
        {"id": 1, "name": "[UPD] Egg Throw 🥚", "playing": 1234, "rootPlaceId": 11},
        {"id": 2, "name": "Fish Life", "playing": 99, "rootPlaceId": 22},
    ]
}
ICONS = {
    "data": [
        {"targetId": 1, "state": "Completed", "imageUrl": "https://tr.rbxcdn.com/icon-1"},
        {"targetId": 2, "state": "Pending", "imageUrl": ""},
    ]
}
THUMBS = {
    "data": [
        {"universeId": 1, "thumbnails": [{"state": "Completed", "imageUrl": "https://tr.rbxcdn.com/t-1a"}]},
        {"universeId": 2, "thumbnails": [{"state": "Completed", "imageUrl": "https://tr.rbxcdn.com/t-2a"}]},
    ]
}


class Response(io.BytesIO):
    def __init__(self, data, url):
        super().__init__(data)
        self.url = url

    def geturl(self):
        return self.url


def routes(url):
    if "get-sort-content" in url:
        return json.dumps(CHART).encode()
    if "/v1/games?" in url:
        return json.dumps(DETAILS).encode()
    if "/media" in url:
        video = url.endswith("/1/media")
        return json.dumps({"data": [{"assetType": "GamePreviewVideo"}] if video else []}).encode()
    if "/games/icons" in url:
        return json.dumps(ICONS).encode()
    if "multiget/thumbnails" in url:
        return json.dumps(THUMBS).encode()
    if url.startswith("https://tr.rbxcdn.com/"):
        return PNG
    raise AssertionError(f"unexpected url {url}")


@pytest.fixture
def network(monkeypatch):
    seen = []

    def fake(request, timeout=0):
        seen.append(request.full_url)
        return Response(routes(request.full_url), request.full_url)

    monkeypatch.setattr(media.urllib.request, "urlopen", fake)
    monkeypatch.setattr(live, "PAUSE", 0)
    return seen


def test_slugify_drops_tags_and_emoji():
    assert live.slugify("[🎄UPD] Fish It! 🐟") == "fish-it"
    assert live.slugify("🎁") == "game"


def test_fetch_live_writes_art_sheets_and_index(tmp_path, network):
    games, failures = live.fetch_live(tmp_path, limit=5, thumbs=2)

    assert failures == []
    folder = tmp_path / live.LIVE_DIR
    assert (folder / "icons" / "egg-throw.png").read_bytes() == PNG
    assert (folder / "thumbnails" / "egg-throw-1.png").is_file()
    assert (folder / "thumbnails" / "fish-life-1.png").is_file()
    assert not (folder / "icons" / "fish-life.png").exists()  # its icon was still pending
    assert (folder / "sheets" / "icons.jpg").is_file()
    assert (folder / "sheets" / "thumbnails-1.jpg").is_file()
    index = (folder / "README.md").read_text(encoding="utf-8")
    assert "| 1,234 |" in index and "https://www.roblox.com/games/11" in index
    assert games[0].has_video and not games[1].has_video


def test_fetch_live_replaces_the_previous_run(tmp_path, network):
    stale = tmp_path / live.LIVE_DIR / "icons" / "old-game.png"
    stale.parent.mkdir(parents=True)
    stale.write_bytes(PNG)

    live.fetch_live(tmp_path, limit=1)

    assert not stale.exists()


def test_fetch_live_refuses_an_unknown_chart(tmp_path, network):
    with pytest.raises(media.FetchError):
        live.fetch_live(tmp_path, sort="everything")
    assert network == []


def test_images_only_come_from_roblox(tmp_path, network):
    with pytest.raises(media.FetchError):
        live.save_image("https://example.com/icon.png", tmp_path / "icon.png")
    assert not (tmp_path / "icon.png").exists()


def test_a_fake_image_is_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(
        media.urllib.request,
        "urlopen",
        lambda request, timeout=0: Response(b"<script>", request.full_url),
    )
    with pytest.raises(media.FetchError):
        live.save_image("https://tr.rbxcdn.com/x", tmp_path / "icon.png")


def test_cli_live_reports_what_it_saved(library, network, capsys):
    assert main(["--root", str(library), "live", "--limit", "2"]) == 0
    assert "2 games, 1 icons" in capsys.readouterr().out
