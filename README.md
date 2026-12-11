# Kana, again

A kana trainer for relearning hiragana and katakana, then reading real words and sentences faster. It's a single HTML file with no build step and no server.

- **Drill**: type the sound of each kana, or pick the kana by its sound. Weak and slow characters come back more often. A hanamaru circle marks each correct answer.
- **Read**: timed reading of words and sentences, limited to the rows you're studying.
- **Rhythm**: a taiko rhythm game. A kana (or a sound, in reverse mode) lands on the drum on beat 1. Answer on beat 3 by picking one of the four answers around the drum: arrow keys, W A S D, click or tap. On-beat streaks raise a ×1–×5 multiplier, and each level adds an instrument (taiko, shaker, bass, koto, bells and pad) and stronger effects. After a round you can replay the kana you missed. Cheat mode (enter the Konami code on the Rhythm tab) plays the full band and hits every beat for you.
- **Chart**: the kana chart coloured by mastery. Tick rows to practise them.

**Progress and learners.** Progress is stored in your browser, one record per learner. On the Chart tab you can add learners, download a save file (`.json`), open one, or copy and paste a save code to move progress between devices or browsers.

**Sound.** Every kana plays a native recording (see credits below). 96 of the words play a native recording too; other words and sentences use your browser's Japanese voice where one is installed, and are otherwise spelled out with the kana recordings. In the rhythm game you hear each kana as you hit it, and in Sound → kana mode the sound plays as the prompt. Speech input lives on the `voice` branch.

## Generating the pronunciation audio

`tools/make_audio.py` creates the `audio/` folder with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (Apache-2.0). Kokoro's Japanese voices were trained on CC BY audiobook recordings (see its VOICES.md), so keep this credit with the audio: *Voices: Kokoro-82M by hexgrad; jf_gongitsune, jf_nezumi, jf_tebukuro and jm_kumo trained on CC BY audiobooks.*

## Audio credits

`audio/kana/*.mp3`: 104 kana recordings from the **Kana Sounds** dataset by Arsalan Anwari (https://huggingface.co/datasets/arsalan-anwari/kana-sounds). Recordings from FUN Japanese Learning (https://funjapaneselearning.com). Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Files as collected and renamed to Hepburn romaji in the Kana Keiko project (https://github.com/riosnav/kana-keiko); otherwise unmodified.

`audio/words/*.mp3`: 96 word recordings from **Japanese vocabulary pronunciation audio** by Tofugu and WaniKani (https://github.com/tofugu/japanese-vocabulary-pronunciation-audio), CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Only the male Tokyo-accent recordings are used; files are unmodified apart from renaming.

## Speech recognition (Say it, beta)

`models/vosk-model-small-ja-0.22.tar.gz` is the small Japanese model from [Vosk](https://alphacephei.com/vosk/models) (Apache 2.0), repackaged for the browser by `.github/workflows/vosk-model.yml`. `models/vosk.js` is [vosk-browser](https://github.com/ccoreilly/vosk-browser) 0.0.8 (Apache 2.0). Recognition runs entirely on the device.

The default engine is **Powered by Moonshine AI**: `models/moonshine/` holds the quantized ONNX export of [Moonshine Tiny JA](https://huggingface.co/moonshine-ai/moonshine-tiny-ja), licensed under the Moonshine AI Community License (see `models/moonshine/LICENSE.txt` and `NOTICE.txt`). It runs with [onnxruntime-web](https://github.com/microsoft/onnxruntime) (MIT, `models/ort/`). Both are fetched by `.github/workflows/moonshine-model.yml`. Rather than transcribing freely, the app scores how likely each kana is to be what you said, and accepts your answer when the target is in the top two.
