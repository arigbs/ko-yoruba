# Kọ́ Yorùbá

A practice app for 1,000 Yorùbá words and short phrases, each with its meaning in English and audio playback in Yoruba.

Current version: **v.0.0.0.1**

- Click **Play** and release to hear the word.
- Hold **Play** to move to the next word.
- Space plays the current word. Right arrow or Enter goes to the next word. Left arrow goes back.
- The hamburger menu sets volume, chooses all 1,000 words, one of the five groups, or one word cluster, and turns the word bar on or off.
- Search finds a word from Yorùbá or English. Tone marks are optional. Click a result to hear it.
- About describes the app. The dada logo and `@dada_universe` sit at the bottom of every menu tab.
- The word bar at the bottom scrolls from 1 to 1,000. The five group labels jump to the start of that section.

The web app is published at `https://arigbs.github.io/orita/apps/ko-yoruba/`.

## Layout

- `index.html`, `styles.css`, `app.js`, `version.js`, `main.js`: the app
- `assets/`: accepted audio, fonts, logo, and inventory
- `data/`: the 1,000-word list and audio manifest
- `scripts/`: rebuild inventory, refresh accepted clips, copy the web app into Oríta
- `VERSION`: display version shown in the app

Audio generation and review stay in the NaijaML TTS workspace. This repo keeps only the accepted clips the app plays.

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

If the TTS workspace is not at `C:\Users\dadaa\Documents\naiijaML_tts_test`, pass `--tts-root` or set `KO_YORUBA_TTS_ROOT`.

## Publish the web app through Oríta

```powershell
python scripts/sync_web_app.py
```

This copies the static app into the sibling `orita` repo at `public/apps/ko-yoruba/`. Then commit and push Oríta to publish GitHub Pages.

## Portable Windows executable

```powershell
npm install
npm run pack
```

The executable is written to `dist/KoYoruba.exe`. The 1,000 clips are packed inside it.
