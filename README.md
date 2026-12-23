# Final Fantasy Mystic Quest: Widescreen, Easy on the Eyes

**The Super Nintendo's Mystic Quest, rebuilt as a native Linux program for people whose eyes notice everything.**

A gentle little adventure from 1992, now in widescreen, gliding at 240 pictures a second, with a camera that starts and stops softly, water that flows instead of ticking, and battles that no longer flash white in your face.

It started with one question: *why does walking across this map hurt my eyes?* The answer turned out to be a chain of small things: whole-pixel jumps, sudden stops, uneven timing, hard flashes. Each one was measured in the running game first, then fixed. This page shows how.

**Linux only, released as an AppImage. You need your own copy of the game (ROM).**

| | |
|---|---|
| **240** | pictures a second, from a game that draws 60 |
| **¼ pixel** | the size of one step of the map while walking |
| **16:9** | world map, towns, dungeons and battles, with more world instead of a stretched picture |
| **60 out of 60** | on a plasma or tube TV: in the last test every one of 5,015 pictures came exactly on time |
| **0** | changes to the story, the enemies or the music, and only two to the speed: Dash and Battle speed, each with a switch |

**Jump to:** [Features](#features) · [Download and play](#download-and-play) · [Monitor or TV?](#monitor-or-tv) · [What computer you need](#what-computer-you-need) · [How the tricks work](#how-the-tricks-work) · [Troubleshooting](#troubleshooting)

---

## Features

Everything here is a row in the **Comfort menu**: press **Ctrl+M**, or **Select + L** on a controller. Don't like something? Turn it off, and that part of the game is back to the original. Changes are saved at once.

### Easy on the eyes

| Row | Choices (**default**) | What it does |
|---|---|---|
| **Pictures/sec** | 60 / 120 / **240** | Four even pictures per game step instead of one picture held for four refreshes. *Next start.* |
| **Camera** | Instant / Gentle / **Soft** | The map picks up speed and slows down softly. |
| **Still soften** | Off / Light / **Medium** / Strong | For monitors. No sudden snap to razor sharpness when the picture stops. |
| **Smooth movers** | **On** / Off | Townspeople, flowing water and bobbing enemies glide instead of hopping. |
| **Screen shake** | **Calm** / Shown | No Quake shake in battle, no Volcano rumble on the world map. |
| **Attack flash** | **Off** / Soft / Original | The white tint over the background when you hit. |
| **Fire flash** *(new)* | **Off** / Dim / Original | The red pulse behind the Fire spell. *Dim* goes dark, but not red. |
| **Battle start** | **Off** / Soft / Original | The white flash when a battle begins. |
| **Enemy flash** | Off / **Yellow** / Original | The glow of an enemy taking its turn: soft yellow instead of white. |

The moving bridges in the volcano glide too, and walking into an enemy no longer makes the camera jump. Those two have no row.

### Widescreen *(new)*

| Row | Choices (**default**) | What it does |
|---|---|---|
| **Widescreen** | **16:9** / Off | More of the maps and battles at the sides. The item menu and the save and load screens fill the screen. *Next start.* |
| **Whole pixels** | Off / **On** | For the 4:3 picture: every game pixel exactly the same size, with black borders. Has no effect in 16:9. *Next start.* |

### Gameplay

| Row | Choices (**default**) | What it does |
|---|---|---|
| **Dash** | **On** / Off | Benjamin walks twice as fast in towns and dungeons, always in whole steps on the grid. No button to hold. |
| **Battle speed** | Normal / **2x** / 3x | Battles run faster, sound included. Towns, maps and menus stay at normal speed. |

### And also

Save states with pictures, rewind, PS4 and other controllers, and a TV mode for plasma and tube TVs ([below](#monitor-or-tv)).

---

## Download and play

1. Download the `.AppImage` from the [Releases](../../releases/latest) page.
2. Make it executable: right-click it, open **Properties → Permissions**, and tick **Allow executing as program**. Or run `chmod +x` on the file in a terminal.
3. Double-click it. When asked, choose your own ROM of **Final Fantasy - Mystic Quest (USA)**. The game checks that it's the right one and remembers it.

**Which ROM?** The USA release, SHA-256 `f71817f55febd32fd1dce617a326a77b6b062dd0d4058ecd289f64af1b7a1d05` (CRC32 `2c52c792`). A copier header is fine. Other versions are refused before the game starts.

| Key | What it does |
|---|---|
| **Ctrl+M** / **Select + L** | Comfort menu |
| **Alt+Enter** | Fullscreen |
| **Shift+F1 … F10** | Save state 1–10 |
| **F1 … F10** | Load state 1–10 |
| **F11** | Save states with pictures |
| **F12** | Rewind |
| **Tab** (hold) | Fast forward |
| **P** / **Shift+P** | Pause (dimmed / plain) |
| **PrintScreen** | Screenshot |

Keys and buttons can be changed in the launcher and in `config.ini`.

Settings, in-game saves and save states are kept in `~/.local/share/FFMQEyeComfort`, so they survive updates.

> **Careful with old save states.** A save state also holds the game's own save file from that moment. Load an old state and quit, and the older save is back. So save inside the game before you load an old state.

---

## Monitor or TV?

One row decides: **Screen**. Change it, then restart the game.

| Screen | What it does | For |
|---|---|---|
| **Monitor** | 120 or 240 pictures a second, widescreen, still softening | An LCD, LED or OLED monitor, best at 120 Hz or more |
| **TV 60 Hz** | 60 pictures a second paced by the TV itself, whole-pixel scaling, the original 4:3 shape | A plasma TV, a tube TV, or any 60 Hz screen |
| **TV fill** | The same, but bigger, with a little shimmer while scrolling | A TV where you'd rather have the size |

On a 60 Hz *monitor*, you can also keep Screen on Monitor and set **Pictures/sec** to 60. Widescreen needs 120 or 240.

**Why a plasma or tube TV wants 60, not 240.** These screens light each picture for a moment, then go dark, so motion stays sharp to your eye. A monitor holds each picture until the next one comes, and your eye smears it. The 240 pictures a second are there to fight *that*. A TV doesn't have the problem. What it needs is perfect timing: never a picture skipped, never one shown twice.

**On the PC:** switch off a desktop compositor that also waits for the screen, or the game stutters at about 40 pictures a second. On XFCE that's *Window Manager Tweaks → Compositor → Enable display compositing*.

**On the TV:** use *Game* mode, turn motion smoothing off, and set the picture size to *Just Scan* or *Screen Fit*. Plasma screens can keep a faint image of things that never move, so take breaks.

---

## What computer you need

| | 240 Hz monitor, widescreen | Plasma or tube TV, 60 Hz |
|---|---|---|
| **Processor** | AMD Ryzen 7 2700 | Intel Core i5-4670K (2013) |
| **Graphics card** | AMD Radeon RX 6600 | AMD Radeon HD 7800 |
| **Screen** | 1920 × 1080 at 240 Hz | 1024 × 768 at 60 Hz |
| **System** | CachyOS, KDE Plasma, Wayland | CachyOS, XFCE, X11 |

These two computers are what was really tested, and it runs smoothly on both. Anything similar or newer should be fine, but that's my guess. If you try something else, I'd love to hear how it went.

**Where the work goes.** The game has 16.7 milliseconds for each step. On the Ryzen the game itself needs about 4 of them, and a second processor core builds the layers of the picture in about 2 more.

**About the Linux version.** The AppImage uses your system's basic library, **glibc 2.43 or newer**. Up-to-date Arch, CachyOS and Fedora 44 have that; many others don't yet. To see yours, run `ldd --version`. You also need OpenGL 3.3, which any graphics card of the last ten years has.

**Windows:** there is no build, because I couldn't test one.

---

## How the tricks work

The game's own Super Nintendo code was recompiled to C with [SNESRecomp](https://github.com/RetroPortingToolKit/snesrecomp), so it runs as a PC program rather than in an ordinary emulator. It still thinks it's on a Super Nintendo: 60 steps a second, one picture each. The port looks at how every one of those pictures is built, and **makes a better one from the same parts.** The game itself never notices.

**In this section:** [240 pictures](#240-pictures-out-of-60) · [Still softening](#still-softening-blurring-the-picture-so-it-looks-sharper) · [Soft camera](#soft-camera-a-map-with-weight) · [Smooth movers](#smooth-movers-learning-the-rhythm) · [Moving bridges](#the-moving-bridges-a-picture-that-rolls) · [Widescreen](#widescreen-looking-over-the-edge) · [Calm screen](#a-calm-screen-changing-a-few-numbers) · [Dash and battle speed](#dash-and-battle-speed) · [TV mode](#tv-mode-the-tv-is-the-clock)

### 240 pictures out of 60

Walking scrolls the map exactly **1 pixel per game step**. A 240 Hz monitor shows each of those pictures four times, and then the whole map jumps. Eyes that follow the map see that as judder and smear.

**Taking the picture apart.** A Super Nintendo picture is made of layers: map, water, text, and up to 128 little sprites. Once per step, a second processor core rebuilds each layer as its own picture, a bit larger than the screen. The graphics card then stacks them up four times, each time slid along by another quarter of the way.

**No blur from the sliding.** The picture is put together at four times its size. So a quarter of a game pixel is exactly one pixel of that bigger picture, and every pixel stays a clean square while it moves.

**Trust, but check.** Every rebuilt picture is compared with the game's own, **pixel for pixel**, before you see it. If anything is different, that one step shows the game's picture instead. In one long test session, 10,197 pictures were compared: not one was wrong.

**The price** is a little delay: one game step (17 milliseconds) because the game runs ahead on the other core, and up to one more for the pictures in between.

### Still softening: blurring the picture so it looks sharper

This is the strangest trick here, and the one you'll miss most when it's off.

On an LCD or OLED monitor, every picture stays lit until the next one arrives. While your eyes follow a moving map, each held picture smears a tiny bit across your retina. Even at 240 Hz a scrolling map looks *slightly* soft. The moment you stop walking, the smear is gone and the picture snaps to razor sharp. That snap happens every time you stop, hundreds of times an hour, and sensitive eyes read it as a small flash. Fine patterns show it most: the ice walls of the Wintry Cave, dithered floors, water.

The usual cures work on the moving side: black pictures in between, a flickering backlight, more pictures per second. This one goes the other way: **it softens the still picture to match the moving one.**

![Softening fades out while walking and comes back after stopping](docs/images/still-softening.svg)

- The softening is a very light 3 × 3 blur, mixed in at **40 %** (*Medium*).
- **It's sized to match the smear.** At 240 pictures a second, walking moves the map by about one screen pixel per picture. The softening reaches exactly one screen pixel. Pixel art stays crisp, and text stays easy to read.
- **It's tied to the speed of the map.** At walking speed it's gone, because your eyes are already doing the job. Together with the soft camera it fades in and out over about a quarter of a second, and never switches.

Walking, stopping, talking to someone and walking on all look the same. It was first made for this game, and has since moved on to [Final Fantasy I Origins](https://github.com/gabbycat4/FinalFantasy1OriginsEasyOnTheEyes) and [Ninja Gaiden](https://github.com/gabbycat4/NinjaGaiden1Recomp).

A plasma or tube TV has almost no smear to match, so TV mode leaves it off.

### Soft camera: a map with weight

The game's camera has no weight. One step it stands still, the next it moves at full speed. With Dash, that's a jolt twice as big.

Here the map on screen follows the real one like something with a little mass:

![The game's camera jumps to full speed, the soft camera ramps up and down](docs/images/soft-camera.svg)

- **Walking** takes 16 steps to reach full speed, a quarter of a second, and trails the real position by about 8 pixels.
- **Dashing** gets there in 10 steps, with the speed changing by 0.2 pixels per step instead of 2 at once.
- **Braking is planned.** On every step it works out how fast it may still be to stop in time.
- **It fills the holes.** The game's map stands still for one step at the start of each jump. You don't see that any more.
- **It hides its own edges.** The layers are 16 pixels bigger than the screen on every side, so the trailing map never shows a gap.

Only the picture trails. Benjamin's real position, walls, doors and enemies are exactly where they always were.

### Smooth movers: learning the rhythm

Not everything moves every step. A townsperson takes a little hop every few steps. The river drifts one pixel every 8 steps, the water in Spencer's Place one every 15. Against a map that glides, all of that looks like ticking.

The port **watches each mover and learns its rhythm**. Has something made the same move twice at the same distance in time? Then the next one is spread evenly until the one after it. One pixel every 15 steps becomes a slow, steady drift. People trail by a small hop at most, and Benjamin himself is never delayed.

### The moving bridges: a picture that rolls

The volcano is full of moving bridges, and for a long time they still ticked. The reason took a while to find: **they don't move at all.** The bridge stays put, and the game keeps repainting its little 8 × 8 tiles with the same picture, rolled one pixel further.

So the port now looks at the tiles themselves. If a tile's new picture is exactly the old one, rolled by a pixel or so, twice in a row, it's a rolling tile. Those tiles are lifted out of the map into a layer of their own, which can glide.

![The game moves the bridge one pixel every six steps, the port spreads it out](docs/images/moving-bridges.svg)

**The water that came apart.** This worked so well that it also caught the water in Spencer's Place. That water is four different rolling tiles side by side, each going its own way. Gliding pulled them apart, and dark lines ran through the whole cave. Now only strips of one and the same tile may glide. Water stays as the game paints it.

### Widescreen: looking over the edge

The lazy way to widescreen is to stretch the picture. This one shows **342 game pixels across instead of 256**, and the extra ones are real map.

**Maps** were a gift. The whole map lies in the game's memory, ready to be read. The port takes the tiles for the two sides straight from there, and nothing in the game has to be changed for it.

![The 4:3 picture shows 256 pixels of the map in memory, the 16:9 picture 342](docs/images/widescreen-map.svg)

But a map alone isn't a world. These needed their own answers:

- **People and icons.** The game doesn't draw anyone outside its own screen. The port reads the game's list of people, and draws those at the sides itself, moving in step with everyone else.
- **Rooms next door.** Several rooms often share one big map, only a wall apart, so the wide picture gave away what was behind it. Now the port starts at Benjamin and works out what he could reach. The rest stays dark.
- **Doors.** When you walk through one, the next map is already in memory while the old one is still on screen, for up to 48 steps. So the port only believes the memory when it matches the picture.
- **The edge of the world** is black, like the edge of a map should be.

**Battles** were supposed to be impossible: "there is no wide battle picture", said the plan. Then we measured it. A battle background is wallpaper: a piece of wall 64 pixels wide, four times in a row, on a floor that repeats every 16. So it simply goes on.

![The battle background repeats, so it continues to both sides](docs/images/widescreen-battles.svg)

**The item menu and the save and load screens** really have nothing more to show. They're boxes on black. So the picture is stretched to fill the screen, and letters come out about a quarter wider.

**Spells** colour the whole background, so the new sides have to join in. They're painted fresh for every step of a spell, with the same colours as the middle.

**The claws.** One evening, two small black claws were peeking in at the left edge of the volcano. They were *Benjamin's own claw weapon*. When it isn't in use, the game parks its pieces just outside the old picture, where nobody could see them. Until now.

### A calm screen: changing a few numbers

Most flashes in this game are a few bytes in its program. So the port changes just those bytes while the game is loading, after checking that they're the ones it expects. Your ROM file is never touched, and with a flash turned off, everything still takes exactly as long as before.

| The effect | What the game does | What you see now |
|---|---|---|
| **Your attack** | Adds 13 of 31 parts of white to the background for 5 steps | Nothing, or 4 parts (*Soft*) |
| **Battle start** | Starts at 24 of 31 parts of white and fades | No white |
| **Enemy's turn** | The enemy glows white, twice | A soft yellow |
| **Quake** | Shakes the background 5 pixels, back and forth, for 2 seconds | It stands still |
| **Volcano rumble** | Rocks the world map 2 pixels sideways, back and forth, for half a second | It stands still |
| **Fire** | Halves the light, and pulses red from 0 to 31 and back | Only the flames, or a steady dark (*Dim*) |

![Fire lays a pulse of red over the background, with the flash off there is none](docs/images/fire-flash.svg)

The flames, the damage and the sounds are all still there.

### Dash and battle speed

**Dash.** Walking twice as fast is easy. Walking twice as fast *without ever leaving the grid* means two pixels per step instead of one, starting only at the beginning of a tile. There's no button for it, because every button in this game already does something.

**Battle speed.** At 2x or 3x, two or three game steps are played for every one you see, with the sound sped up to match. It starts and ends with the battle.

### TV mode: the TV is the clock

A Super Nintendo makes 60.1 pictures a second, a TV shows 60.0. The difference sounds like nothing, but every ten seconds or so it costs you a picture, and you see a hitch. In TV mode **the TV sets the pace**, and the game follows by running a tiny bit slower.

In the last test on the plasma, 5,015 pictures were shown. Every single one stayed for exactly one refresh.

### Want even more detail?

The changes to the engine (layers on the graphics card, pictures in between, second core, TV timing) are public, in [this fork of SNESRecomp](https://github.com/gabbycat4/snesrecomp/tree/eye-comfort). The figures on this page are drawn by [`docs/readme_figures.py`](docs/readme_figures.py). The curves come from the port's own formulas and the game's own numbers, and the two pictures of maps and walls are sketches.

---

## Troubleshooting

- **It stutters at 240:** turn on your monitor's FreeSync or G-Sync (KDE: *Adaptive sync: Always*), close busy programs, or try 120.
- **The flash at starts and stops is still there:** check that Camera is *Soft* and Still soften is *Medium*, then try *Strong*.
- **It stutters on a TV:** a desktop compositor is probably waiting for the screen a second time. See [Monitor or TV?](#monitor-or-tv)
- **Black bars at the sides:** Widescreen needs Screen on *Monitor* and Pictures/sec at 120 or 240. The title screen always has them.
- **The sound comes out of the controller:** a wired PS4 controller is also a sound card. Pick your speakers in your system's sound settings.
- **The AppImage won't start:** see [About the Linux version](#what-computer-you-need). If FUSE is missing, run it with `--appimage-extract-and-run`.

---

## Legal

You must own *Final Fantasy Mystic Quest*. No ROM is included here or in the download.

*Final Fantasy* is a trademark of Square Enix. This is an unofficial fan project, not affiliated with or endorsed by Square Enix or Nintendo.

This project is licensed under the PolyForm Noncommercial License 1.0.0 ([`LICENSE`](LICENSE)): free to use and share, not to be sold.

## Credits

- [SNESRecomp](https://github.com/RetroPortingToolKit/snesrecomp), by Matthew Stanley and the Retro Porting Toolkit team: the recompiler and engine this is built on.
- [recomp-ui](https://github.com/mstan/recomp-ui): the launcher.
- Their own licences apply, and are in the AppImage under `usr/share/doc`.
- Easy-on-the-Eyes work by gabbycat4, with Claude (Anthropic).
