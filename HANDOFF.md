# Hogwarts Legacy iOS — engineering notes

Title `0100F7E00C70E000`, update v327680 (1.0.5), UE 4.27, 5 DLC, 65,047 shaders. Started 2026-12-15.

## Local layout the tools expect
`nxnative/` (upstream at `patches/BASE.txt` + the patch), `input/` (dumps; the build tree is `input/0100F7E00C70E000_build`),
`tools/`, `art/` (wallpaper and icon, not here). Never commit keys, dumps, the build tree, RomFS, `.ipa` files, run logs or artwork.

## What the patch adds
1. **Launcher** `dm/ios/Sources/LauncherHogwarts.swift`, on when the profile's `launcher_theme.txt` says `hogwarts`: wallpaper with
   wand light and sparks, Play plate, settings index, note card, five house colours (also tint the touch controls, UserDefaults
   `DmPadColor`), a settings book, GitHub button. Surfaces: `launcher_paper.jpg`; lettering: `launcher_font_own.*` if present,
   else `launcher_font_bold.otf`. `build_ipa.sh` copies these from the profile. Persona and Requiem launchers come along from earlier ports.
2. **Touch theme 4** in `DmGamepad.m` (`touch_theme hogwarts`). Labels are the game's default actions. SPELL X/A/B/Y presses ZR, then
   the face button 80 ms later for at least 80 ms, then lets go of ZR (`comboBits`); ANCIENT = L+R. The camera swipe area is the right half.
3. **Textures** `DM_TEXTURE_FORMAT` auto / bc / astc (iOS). ASTC: BC7 → ASTC 4x4 at load (same size, on the CPU), BC4 and BC6H are decompressed.
   The run log's "memory by texture format" line shows what was converted. (Its "no BC: … BC7 … decompressed" line is stale wording.)
4. **Screen fill** `DM_SCREEN_FILL` fit / zoom / stretch. **Defaults**: 30 fps + frame generation (`launcher_default`).

`config/app-env.txt`: no full pipeline prebuild (`DM_PSO_PREBUILD=0`), frame generation at 0.75 scale.

## Phone runs (V1, iPhone 17 Pro, 2026-12-15)
- Automatic, ~12,900 frames: median 33.3 ms, GPU 12–16 ms, footprint 2.9 → 4.07 GB, thermal state 1, no crash seen. Pauses of 9.6 s (first frame),
  4.9 s and 3.4 s. Shader prepare 252 s, stopped at 6,182 of 11,433 on the memory floor.
- ASTC, 6,300+ frames: median 33.3 ms, p95 34–37 ms, GPU 13–15.5 ms, footprint 3.18 → 3.68 GB. 316–320 BC7 textures held as ASTC.
  GPU writes into 512×512 BC4 textures were dropped ("not written into its storage").

## Phone run (V2, iPhone 17 Pro, 2026-12-15)
- 60 fps, frame generation off, docked, render scale 1.0, stretch, Automatic textures, 8,700 frames (~2.5 min): median 16.6–16.7 ms at every report,
  p95 17.5–20.7 ms after loading, GPU median 13–15.4 ms in play, about 3.7 GB resident, thermal state 1, no RED lines, no memory warnings.
  Long frames only while loading (5.8 s for the first).

## Not checked
- Long 60 fps sessions and heavy areas. The game on a Mac (that shader build was never finished). Phones without BC.
- L+R for ancient magic is from general knowledge, not from the game's ini.

## Simulator preview
`tools/preview/` needs xcodegen. Beside it put `nx` (a link to the patched nxnative) and, inside it, `dm/` with `launcher.json`,
`launcher_theme.txt`, `launcher_paper.jpg`, the font and optionally `launcher_bg.jpg`. Then `SIM=<simulator id> bash b.sh`. Launch with `PREV=pad` for the touch controls.
