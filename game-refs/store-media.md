# Store media of top games

What the icons, thumbnails, and trailers of Roblox's most played games do, grouped by technique.
Use it to set the bar before you make store art. Never copy them. Learn the move, then do it with this game's own content.

Notes written 2026-12-16 from the top 30 games of Roblox's `top-playing-now` chart. Games change their art often, and many add holiday art in December.
If these notes are more than 6 months old, run `roblox-refs live`, look again, and update this page.

## Get the images
Download what these games show today:
```bash
uv run --project tools roblox-refs live                          # the 30 most played games
uv run --project tools roblox-refs live --sort up-and-coming     # new games that grow fast
uv run --project tools roblox-refs live --limit 60 --thumbs 10   # more games, every thumbnail
```
Files land in `game-refs/live/`, which Git ignores. Look at `game-refs/live/sheets/` first: each sheet shows many games at once.
`game-refs/live/README.md` lists the games in chart order, with live players and the game page.
Each run replaces the folder. For older art of 257 games by genre, see the genre folders here.

## Icons
About half of the top 30 icons have no words at all. Most of the rest have only the game's logo.

### One face, huge emotion
- **99 Nights in the Forest**: a deer monster's face fills the square, eyes wide, mouth open, on pure black. No text.
- **Road to Area 51**: a green alien peeks over a wooden fence. Only its eyes and hands show. It makes you curious.
- **Adopt Me!**: a pet's face with big shiny eyes fills the top. The logo sits in a band at the bottom.
- **Hyper Realistic Ragdoll**: a glowing blue skull-face avatar, centred, against a plain sky. One strange idea, nothing else.
The move: crop so the face fills 70 to 90 percent of the square. One emotion, readable at 50 px.

### The whole loop in one picture
- **Chop a Tree and Grow an Egg**: an avatar chops a tree, red arrows lead to apples, then to a glowing egg. You see the loop before you read a word.
- **Steal An Egg**: an avatar runs off with a giant ornate egg while its huge guardian monster stands beside it.
- **Throw An Egg Into Space**: an avatar throws a rainbow egg with a "?" on it straight at you.
The move: show the verb (chop, steal, throw) and the reward in one frame. These are new, fast-growing games. Their name says what you do, and the icon proves it.

### Two things against each other
- **Murderers VS Sheriffs**: a knife and a revolver on a red and blue diagonal split, with "VS" in the middle.
- **Murder Mystery 2**: one knife and a red "2" on black. Very simple, very high contrast.
The move: 2 strong colours, 2 objects, nothing else.

### Logo first
- **Blox Fruits**, **Brookhaven**, **Bee Swarm Simulator**, **Anime Pixel Legends**, **Steal an Anime Pack**, **Forsaken**: the logo is big and glossy, over the main character or scene.
The move: players already know these names, so the logo works. A new game is unknown, so a logo-only icon shows nothing about the game.

### Updates and seasons
- In December most top icons add Santa hats, snow, lights, or a red and green palette, and keep the layout. Examples: Snipe For Animals, Fish It!, Steal a Brainrot, Adopt Me!, Fisch.
- **Anime Pixel Legends** adds a small gold "UPDATE 3" banner at the top.
The move: keep the layout players know and change the dressing. Remove it when the event ends.

## Thumbnails

### A big number as the headline
- **Steal a Brainrot**: "$997,151,167/s" across the top of every thumbnail, over the rare creature and its rarity label ("SECRET").
- **Steal An Egg**: the egg name in rainbow letters, then "$89,121Sp/s" in green under it.
- **Snipe For Animals**: distance markers "100m", "200m", then a huge "999m" by the target.
- **Steal an Anime Pack**: "1 in 834,821,999" in yellow over a shocked face.
The move: one big number tells you how far the game goes. Gold or green means gain.

### Point at the player
- **Steal An Egg** and **Chop a Tree and Grow an Egg**: a curved red arrow and the word "YOU!" point at the avatar. Others say "YOUR PET!" or "YOUR EGG".
The move: tell the viewer which person in the picture is them.

### The mechanic in one picture
- **Snipe For Animals**: a scope view, or a sniper on the left and a running dinosaur far away on the right.
- **Throw An Egg Into Space**: an avatar stands on Earth and throws an egg in a long arc into a black hole. "???" at the side.
- **Chop a Tree and Grow an Egg**: a first-person axe hits a tree, with a glowing "SECRET" egg beside it.
The move: a player who has never seen the game can guess what you do in it.

### Danger moment
- **99 Nights in the Forest**: a player sleeps by a campfire while a deer monster stands right behind them. Dark scene, one warm light.
- **Road to Area 51**: the view from a driver's seat, a giant spider creature standing on the road ahead. Cold blue light.
- **Forsaken**: red-lit killers in silhouette, the logo small in a corner.
The move: the threat is close and the hero has not seen it yet. One strong light colour in a dark scene.

### Before and after
- **Anime Pixel Legends**: "AWAKEN YOUR POWER!" A small hero on the left, a big red arrow, and a dark powered-up form on the right. Fire and lightning behind.
The move: weak to strong, joined by an arrow. This is the "LVL 1 vs LVL 999" format.

### A series that changes one thing
- **Fish It!**: 4 thumbnails, the same scared avatar and the same dock. Only the giant catch changes: a snow whale, a sea monster, a white dragon, a fire dragon.
- **Steal a Brainrot**: the same header and the same avatar. Only the creature changes.
- **Steal An Egg**: the same pose, carrying the egg away. The monster and the place change.
Roblox staff advise different hooks for different players ([DevForum, 2025-02-13](https://devforum.roblox.com/t/5-tips-from-roblox-staff-to-get-the-most-out-of-thumbnail-personalization/3471689)). These games vary only the subject, not the layout. Nobody outside those studios knows which works better for them.
Make different hooks first.

### Own a look
- **RIVALS**: every thumbnail is red figures fighting on white fog. No text. You know it is RIVALS from the colours alone.
- **Volleyball Legends** and **Toilet Tower Defense**: anime-style key art with speed lines and glow. It looks like a poster, not a screenshot.

### Update banners
- **Dress To Impress**: "Winter 26 UPDATE" in a script logo next to a glowing character in ice blue.
The move: name the update and show its best new item.

### A plain screenshot can still be top 30
- **The Strongest Battlegrounds**: a plain grey in-game screenshot with a crater and one small character.
Do not learn from this one. The game was already famous. A new game with this thumbnail would get few clicks.

### What almost all of them share
- Bright 3D renders, not raw screenshots. Soft light, a clean outline or glow on the subject, and a blurred or simple background.
- Plain, classic avatars (the default look), so any player can see themselves in the picture.
- Faces show a strong emotion: scared, shocked, grinning.
- At most 4 words, often none.
- Nothing important in the bottom band, where Roblox shows the player count ([Roblox docs: thumbnails](https://create.roblox.com/docs/production/promotion/thumbnails)).

## Trailers and video previews
Videos cannot be downloaded. Watch them in the browser pane, and take screenshots at the beats that matter.

### Official trailers on YouTube
Checked 2026-12-16: each one is on the developer's own channel.
| Game | Video | Channel | Kind |
|---|---|---|---|
| Forsaken | [New Beginnings, Official Trailer](https://www.youtube.com/watch?v=v_-qaaQAtzs) | ForsakenRBLX | Update trailer |
| Forsaken | [Double Trouble, Launch Trailer](https://www.youtube.com/watch?v=YwFDtefI2U4) | ForsakenRBLX | Update launch |
| Forsaken | [Summer Games, Official Trailer](https://www.youtube.com/watch?v=GjXPTQKdt94) | ForsakenRBLX | Seasonal event |
| DOORS | [Teaser Trailer](https://www.youtube.com/watch?v=me_w3eDtYRo) | LSPLASH | Teaser before release |
| Pet Simulator 99! | [Reveal Trailer](https://www.youtube.com/watch?v=SDngY9kV_m4) | BIG Games | Reveal before launch |
| Rob an Egg | [Official Game Trailer](https://www.youtube.com/watch?v=GeXVJ6nnaT0) | Atrium Studios | Launch |
| Slimera | [BETA, Official Roblox Trailer](https://www.youtube.com/watch?v=wXKPzK_eFqA) | YongBros Games | Beta launch |
| DUMP | [Official Cinematic Trailer](https://www.youtube.com/watch?v=SZGMdb0ZyzM) | CayPlay | Cinematic launch |
| Aooni Nightmare | [Trailer](https://www.youtube.com/watch?v=CaNv84B5XwA) | Official Aooni channel | Launch |
Many YouTube videos called "official trailer" are fan uploads. Check the channel before you add one here.

### Roblox video previews
These games had a video preview on their game page on 2026-12-16: Anime Pixel Legends, Adopt Me!, Brookhaven RP, Snipe For Animals, RIVALS, 99 Nights in the Forest, Fish It!, Road to Area 51, Roburbia, Chop a Tree and Grow an Egg, Throw An Egg Into Space, Murderers VS Sheriffs, Catalog Avatar Creator, Dress To Impress, Volleyball Legends, Steal an Anime Pack.
`game-refs/live/README.md` lists which games have one today, with the page link.

### How to study one
Watch it once at normal speed. Then fill this table for it:
| Time | Beat | What you see | Text on screen |
|---|---|---|---|
Note when the first action happens, the length of the shortest and longest shots, when the logo first shows, and how it ends.
When you break one down, add the table to this page under the game's name, so the next game can use it.

## Rights
The art and videos belong to their games and creators. Study them, never reuse them. See the [rights section](../README.md#rights).
