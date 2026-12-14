# Final Fantasy Mystic Quest Recompiled: Easy on the Eyes

A native PC port of **Final Fantasy Mystic Quest** (SNES, USA), built with
[SNESRecomp](https://github.com/RetroPortingToolKit/snesrecomp). The game's own
65816 code is recompiled to C and runs natively at the speed of the real console,
with additions made for comfortable play on modern screens:

- **240 pictures a second, put together on the graphics card.** Once per game
  frame the CPU builds the scene as layers (map, water, characters, text), and the
  graphics card places them at in-between positions for every picture: the map
  moves a quarter of a SNES pixel at a time on a 1080p monitor. Every frame is
  checked pixel for pixel against the game's own picture; if anything differs, that
  frame shows the game's picture instead.
- **Monitor or TV, one switch.** *Monitor* (120 or 240 pictures a second) or
  *TV 60 Hz* for a plasma or CRT (the TV's own 60, VSync as the clock, whole-pixel
  scaling, or *TV fill* for a bigger picture). Tested on an i5 with a 1024x768
  plasma: every frame exactly one TV refresh, no audio gaps.
- **Soft camera.** The camera speeds up and slows down over a quarter of a second
  instead of jumping from standing to full speed in one frame, and fills the
  game's one-frame pauses (each jump, each corner).
- **Smooth movers.** Townspeople who step every few frames, the flowing river
  water, the drifting sand and water of the Bone Dungeon and bobbing enemies glide
  evenly instead of jumping and holding. On the plasma too.
- **Still softening: easy on the eyes on LED/LCD monitors.** The flash at every
  start and stop is gone. See "Still softening" below.
- **Dash.** Hold O (or Square, L1, R1) in towns and dungeons: Benjamin walks
  twice as fast, in whole steps on the grid, and the scrolling stays perfectly
  even.
- **Battle fast-forward.** Battles run at 2x (or 3x), with the sound sped up too;
  towns, maps and menus stay at normal speed.
- **A calm screen.** No Quake shake in battle, no Volcano rumble on the world
  map, no white flash when you attack or when a battle starts, and a soft yellow
  glow (instead of white) when an enemy takes its turn. Each one can be turned
  back on.
- **No camera jump** when you walk into an enemy (the closing circle before a
  battle).
- An in-game **Comfort menu**, save states with pictures, rewind, PS4 and other
  controllers, and the game runs on a second CPU core so the pictures stay
  evenly spaced.

Everything above changes only how the game is shown (plus dash and fast-forward,
which you control). Every feature has a switch in the Comfort menu.

**You need your own ROM.** This download contains no ROM. You need a dump of
*Final Fantasy - Mystic Quest (USA)* (SHA-256
`f71817f55febd32fd1dce617a326a77b6b062dd0d4058ecd289f64af1b7a1d05`,
CRC32 `2c52c792`; a copier header is fine). The game checks it is the right one
before it runs.

## Download

Get the latest version from the
[Releases page](https://github.com/gabbycat4/FinalFantasyMysticQuestRecomp/releases/latest):

- **Linux:** `FinalFantasyMysticQuest-EasyOnTheEyes-<version>-x86_64.AppImage`.
  Mark it executable (right-click, *Properties*, *Permissions*, or `chmod +x`),
  then double-click it. It is built on CachyOS with SDL 3 inside, so it needs a
  current system: CachyOS, Arch, the latest Fedora and similar. It needs OpenGL
  3.3 (any graphics card from the last ten years).
- **Windows:** no build yet (it could not be tested).

The first time, the game asks for your ROM, checks it and remembers it. Settings,
in-game saves and save states are kept in `~/.local/share/FFMQEyeComfort`, so
they survive new versions of the AppImage.

## The Comfort menu

Press **Ctrl+M** on the keyboard or **Select + L** on a controller. Up/Down picks a
row, Left/Right (or A) changes it, B or Start closes. Changes are saved at once.

| Row | Choices (**default**) | |
|---|---|---|
| Screen | **Monitor** / TV 60 Hz / TV fill | next start |
| Pictures/sec | 60 / 120 / **240** | monitor; next start |
| Whole pixels | Off / **On** | monitor; next start |
| Camera | Instant / Gentle / **Soft** | |
| Still soften | Off / Light / **Medium** / Strong | monitor |
| Dash | **On** / Off | |
| Dash button | **O (A)** / Square (Y) / L1 (L) / R1 (R) | |
| Battle speed | Normal / **2x** / 3x | |
| Screen shake | **Calm** / Shown | Quake, Volcano rumble |
| Smooth movers | **On** / Off | |
| Attack flash | **Off** / Soft / Original | |
| Battle start | **Off** / Soft / Original | the white flash |
| Enemy flash | Off / **Yellow** / Original | |

On a 60 Hz monitor, set **Pictures/sec** to 60. In TV mode the monitor-only rows are
greyed out.

**About the dash button:** O is also the game's A button (talk, examine, and the
claw's wall grip), which still works while you hold it. If you would rather keep
them apart, pick another button. Square is also Phoebe's auto/manual switch in
battle.

## Monitor or TV? One switch

| Screen | What it does | For |
|---|---|---|
| **Monitor** | 120 or 240 pictures a second, in-between pictures, still softening | an LCD / LED / OLED monitor, best at 120 Hz or more |
| **TV 60 Hz** | 60 pictures a second paced by the TV (VSync as the clock), whole-pixel scaling, smooth movers at one picture per frame | a plasma TV, a CRT, or any 60 Hz screen |
| **TV fill** | as TV 60 Hz, but the picture fills the screen (some rows a pixel taller, a little shimmer when scrolling) | a TV where you prefer a bigger picture |

Change it in the menu, then **restart the game**.

**Why a plasma TV (or a CRT) wants 60, not 240.** A CRT or a plasma shows each
picture as a short burst of light, so motion stays sharp to your eye. An LCD/LED
monitor holds each picture until the next one and your eye smears it; the 240
pictures a second exist for those monitors. A TV's HDMI input takes 60 pictures a
second: on a TV the game runs at the TV's exact rate, so no frame is ever skipped
or shown twice.

**On the PC: no double VSync.** A desktop compositor that also syncs to the
screen (XFCE's, by default) makes every other picture wait two refreshes: the game
stutters at about 40 frames a second. On XFCE: *Settings -> Window Manager Tweaks
-> Compositor*, untick *Enable display compositing*.

**On the TV itself:** use *Game* mode, turn off motion smoothing, and set the
picture size to *Just Scan* / *Screen Fit*. Plasma screens can keep a faint image
of things that never move: take breaks, and turn on the TV's pixel shift if it has
one.

## Still softening (easy on the eyes)

If an LED or LCD monitor gives you a flash, a shimmer or eye strain every time the
screen starts or stops scrolling, this is for you.

**Why it happens.** A CRT or a plasma lights each picture for a moment, then goes
dark. Your eye sees a sharp picture whether the screen is moving or still. An LED
or LCD monitor *holds* each picture until the next one arrives. When the map
scrolls, your eyes follow it smoothly, but the picture stays put for its whole
refresh. So each picture smears a little across your eye, and moving pixel art
looks slightly soft. The moment the camera stops, the smear disappears and the
picture snaps to razor sharp. Your eyes keep switching between soft-while-moving
and sharp-while-still at every step you take, and many people feel that switch as
a flash, or as strain after a long session. Fine, high-contrast patterns show it
most: the ice walls of the Wintry Cave, dithered floors, water.

**The usual fixes attack the moving side**: black frames between pictures
(strobing), backlight flicker, or more pictures per second. They help, but the
jump between moving and still is still there, and strobing brings its own flicker.

**Still softening works from the other side.** It doesn't try to make motion as
sharp as a still picture. It makes the still picture look the way motion already
does:

- **When the camera is still**, the whole picture gets a very light softening.
  Each screen pixel is blended slightly with its eight neighbours, weighted 1-2-1,
  at 40% strength by default.
- **The softening is sized to match the smear.** At 240 pictures a second on a
  1080p screen, walking moves the map about one screen pixel per picture, and the
  monitor holds each picture for 4 ms. That is a smear of about one screen pixel,
  a quarter of a game pixel. The softening reaches exactly one screen pixel, so a
  still picture looks the way a moving one already did. Pixel art stays crisp,
  edges stay clean, and text stays readable.
- **As the camera speeds up, the softening fades out**, and the monitor's own
  motion softness takes over. When the camera slows down, it fades back in. It's
  linked to the soft camera, which speeds up and slows down over about a quarter
  of a second, so the softening rises and falls on that same curve. The sharpness
  never changes suddenly at a start or a stop.

The result: walking, stopping, talking to someone and walking on all look the
same. It's the calm, even look a plasma or CRT gives, on an ordinary LED monitor.

Comfort menu -> **Still soften**: Off / Light (30%) / **Medium (40%, default)** /
Strong (50%). It changes right away, so you can compare while standing in front of
a busy wall. It needs 120 or 240 pictures a second and works best with **Camera:
Soft** (the default). TV mode leaves it off: a plasma or CRT doesn't need it.

First built for this Final Fantasy Mystic Quest recomp, then brought to
[Ninja Gaiden](https://github.com/gabbycat4/NinjaGaiden1Recomp).

## Controls

Keyboard and controllers can be changed in the launcher and in `config.ini`.

| | |
|---|---|
| Ctrl+M / Select + L | Comfort menu |
| Alt+Enter | Fullscreen |
| Tab | Fast forward (hold) |
| Shift+F1 ... Shift+F10 | Save state 1-10 |
| F1 ... F10 | Load state 1-10 |
| F11 | Save states with pictures |
| F12 | Rewind |
| P / Shift+P | Pause (dimmed / plain) |
| PrintScreen | Screenshot |

**A save state also holds the game's own save (the in-game save file) from the
moment it was made.** Loading an old state and then quitting brings that older
save back. Save in the game before you load an old state.

## Troubleshooting

- **Stutter at 240:** turn on your monitor's FreeSync/G-Sync (KDE: *Adaptive
  sync: Always*), close busy programs, or try 120.
- **The flash at starts and stops is still there:** check Camera = Soft and Still
  soften = Medium (both the defaults); try Strong.
- **On a plasma / CRT the game stutters at about 40 frames a second:** a desktop
  compositor is syncing a second time; see "Monitor or TV?" above.
- **The sound comes out of a PS4 controller:** a wired PS4 controller is also a
  sound card. Pick your speakers in your system's sound settings.
- **The AppImage won't start:** it needs a current Linux (CachyOS, Arch, the
  latest Fedora). If FUSE is missing, run it with `--appimage-extract-and-run`.
- **Wrong ROM:** only the USA release is accepted; other dumps are refused before
  the game starts.

## Tested on

- Ryzen + Radeon RX 6600, 1080p 240 Hz monitor (CachyOS, KDE Wayland)
- Intel i5-4670K + Radeon HD 7800, 1024x768 plasma TV at 60 Hz (CachyOS, XFCE)

## Credits and licences

- [SNESRecomp](https://github.com/RetroPortingToolKit/snesrecomp) (Matthew
  Stanley and the Retro Porting Toolkit team) and
  [recomp-ui](https://github.com/mstan/recomp-ui); their own licences apply (in
  the AppImage under `usr/share/doc`). This port uses a fork of the engine with
  the comfort additions (GPU layers, in-between pictures, the second core, 60 Hz
  TV pacing, the Comfort menu hook, battle fast-forward).
- This project is licensed under the PolyForm Noncommercial License 1.0.0
  (`LICENSE`): free to use and share; not to be sold.
- *Final Fantasy Mystic Quest* is © Square Enix. This project is not affiliated
  with Square Enix. The download contains no ROM; you need your own copy of the
  game.
