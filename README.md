# Kana, again

A kana trainer for relearning hiragana and katakana, then reading real words and sentences faster. It's a single HTML file with no build step and no server.

- **Drill**: type the sound of each kana, or pick the kana by its sound. Weak and slow characters come back more often. A hanamaru circle marks each correct answer.
- **Read**: timed reading of words and sentences, limited to the rows you're studying.
- **Rhythm**: a taiko rhythm game. A kana (or a sound, in reverse mode) lands on the drum on beat 1. Answer on beat 3 by picking one of the four answers around the drum: arrow keys, W A S D, click or tap. On-beat streaks raise a ×1–×5 multiplier, and each level adds an instrument and stronger effects. After a round you can replay the kana you missed. Cheat mode (enter the Konami code on the Rhythm tab) plays the full band and hits every beat for you.
- **Chart**: the kana chart coloured by mastery. Tick rows to practise them.

**Progress and learners.** Progress is stored in your browser, one record per learner. On the Chart tab you can add learners, download a save file (`.json`), open one, or copy and paste a save code to move progress between devices or browsers.

**Sound** uses your browser's built-in Japanese voice where one is installed (most Linux browsers have none). Speech input lives on the `voice` branch.

## Generating the pronunciation audio

`tools/make_audio.py` creates the `audio/` folder with [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) (Apache-2.0). Kokoro's Japanese voices were trained on CC BY audiobook recordings (see its VOICES.md), so keep this credit with the audio: *Voices: Kokoro-82M by hexgrad; jf_gongitsune, jf_nezumi, jf_tebukuro and jm_kumo trained on CC BY audiobooks.*
