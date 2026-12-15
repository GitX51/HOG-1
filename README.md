# Hogwarts Legacy — iOS Port

Runs the original Switch release of Hogwarts Legacy (`0100F7E00C70E000`, update 1.0.5 / v327680) on iPhone through
[nxnative](https://github.com/seedds/nxnative), installed with LiveContainer / Strata. This repo holds only the port's
changes to nxnative, as a patch, plus helper tools. **No game files, keys, game artwork or builds are here:** you need
your own copy of the game.

## Status

| Build | What changed | Result |
|---|---|---|
| HL-V2 | Launcher plates, cards and settings book in old paper, Old English lettering, GitHub button | Plays on iPhone 17 Pro at a steady 60 fps, docked, 100% resolution, no lighting issues seen |
| HL-V1 | Themed launcher, touch controls with spell keys, screen fill, frame generation, BC / ASTC texture switch, 5 DLC | Plays on iPhone 17 Pro at a steady 30 fps, shown at 60 with frame generation |

Measured on an iPhone 17 Pro, docked:

| Build and mode | Textures | Median frame | GPU time | Memory |
|---|---|---|---|---|
| HL-V2, 60 fps | Automatic (BC kept) | 16.7 ms | 13–15 ms | about 3.7 GB |
| HL-V1, 30 fps + frame generation | Automatic (BC kept) | 33.3 ms | 12–16 ms | 2.9 → 4.1 GB |
| HL-V1, 30 fps + frame generation | ASTC | 33.3 ms | 13–15.5 ms | 3.2 → 3.7 GB |

These were different play sessions of different lengths (the 60 fps one was about 2.5 minutes), so the memory numbers are
not a direct comparison. At 60 fps the GPU has little time to spare: heavy areas or a hot phone may dip. Lower Resolution
or use 30 + Frame Gen then.

- About 19 in 20 of the game's textures are ASTC already. The switch only affects the rest, stored as BC.
- Known gap: without BC, writes the game's GPU makes into BC4 textures are dropped, so a few surfaces may show stale
  detail. Use Automatic on phones that read BC (A17 Pro, A18 and later). Other phones always convert.

## Build

```
git clone https://github.com/seedds/nxnative.git && cd nxnative
git checkout $(cat ../Hogwarts-Legacy-iOS/patches/BASE.txt)
git apply ../Hogwarts-Legacy-iOS/patches/nxnative-hogwarts.patch
DM_ENTITLEMENTS=../Hogwarts-Legacy-iOS/config/extended_va.entitlements \
python -u scripts/build_ipa_from_nsp.py <folder with your dumps> -k <prod.keys> --platform ios --romfs separate --gpu none \
  --env-file ../Hogwarts-Legacy-iOS/config/app-env.txt --app-name "Hogwarts Legacy" --icon <icon.png>
```

The RomFS (14.2 GB) goes to the app's Documents folder as `romfs.img` once after installing.

Optional files of your own, in `dm/games/0100F7E00C70E000/`:
- `launcher_bg.jpg`: the launcher's 16:9 wallpaper.
- `launcher_font_own.ttf` or `.otf`: a typeface for the launcher's lettering, used instead of the included one. The port
  was designed with Canterbury, which is free to use but not to republish, so it is not here.

## Tools

- `tools/progress.py <build log>`: live build progress.
- `tools/run-mac.sh`, `tools/machost.py`: run the game on a Mac (expects the local folder layout in HANDOFF.md).
- `tools/make_launcher_art.py <profile folder>`: makes the launcher's included typeface and paper.
- `tools/preview/`: shows the launcher and touch controls in the iOS Simulator (see HANDOFF.md).

## Credits

[nxnative](https://github.com/seedds/nxnative) (MIT) · no-BC texture path from
[nxnative-nobc](https://github.com/mianmuhammadse/nxnative-nobc) · [bcdec](https://github.com/iOrange/bcdec) (MIT) ·
the included launcher typeface is made from STIX Two Math (SIL Open Font License, `licenses/OFL-STIX-Two.txt`).
Hogwarts Legacy is © Warner Bros. Entertainment / Portkey Games; this project is not affiliated with them.
