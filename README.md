# Kọ́ Yorùbá

A practice app for 1,000 Yorùbá words and short phrases, each with its meaning in English and audio playback in Yoruba.

Current version: **v.0.0.0.1**

- Click **Play** and release to hear the word.
- Hold **Play** to move to the next word.
- Space plays the current word. Right arrow or Enter goes to the next word. Left arrow goes back.
- The hamburger menu sets volume, chooses all 1,000 words, one of the five groups, or one word cluster, and turns the word bar on or off.
- Search finds a word from Yorùbá or English. Tone marks are optional. Click a result to hear it.
- The word bar at the bottom scrolls from 1 to 1,000. The five group labels jump to the start of that section.

The web app is published at `https://arigbs.github.io/orita/apps/ko-yoruba/`.
Downloadable builds are on the [releases page](https://github.com/arigbs/ko-yoruba/releases).

## How-to video

A three-minute walkthrough of the web app and the Windows download: [watch or download the how-to video](docs/ko-yoruba-how-to.mp4) (MP4, about 8 MB).

## Layout

- `index.html`, `styles.css`, `app.js`, `version.js`, `main.js`: the app
- `assets/`: accepted audio, fonts, logo, and inventory
- `data/`: the 1,000-word list and audio manifest
- `scripts/`: rebuild inventory, refresh accepted clips, copy the web app into Oríta
- `VERSION`: display version shown in the app

The audio was generated with [NaijaTTS](https://huggingface.co/spaces/naijaml/naijaml-tts).

## Run

```powershell
npm install
npm start
```

## Refresh audio after a TTS correction

1. Regenerate and accept the clip in the TTS workspace.
2. Copy the accepted pack into this repo:

```powershell
python scripts/sync_audio.py
python scripts/build_inventory.py
```

## Release builds

```powershell
npm install
npm run pack
npm run pack-web
```

`npm run pack` writes `dist/KoYoruba.exe`. `npm run pack-web` writes `dist/KoYoruba-web-<version>.zip`. Attach those files to the matching GitHub release. The Oríta app page ships from that release.
