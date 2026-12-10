"""Generate pronunciation audio for Kana, again with Kokoro TTS.

Run from the repo root:  python tools/make_audio.py
Reads the kana, words and sentences straight out of index.html and writes
audio/<voice>/<key>.mp3, where <key> is the hex code points of the text
(spaces removed), e.g. か -> 304b, いぬ -> 3044-306c.
Every kana is made in all five Japanese voices (for playback and for voice
matching); words and sentences in jf_alpha only. Re-running skips files
that already exist, so it is safe to stop and resume.
"""
import json, pathlib, re, subprocess, sys
import numpy as np
import soundfile as sf
from kokoro import KPipeline

ROOT = pathlib.Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text(encoding="utf8")

rows = re.findall(r"\['\w+','(?:basic|dak|yo)','([^']+)'", html)
kana = [k for ks in rows for k in ks.split() if k != "·"]

def block(name):
    m = re.search(r"const %s=parse\(`(.*?)`\)" % name, html, re.S)
    return [l.split("|")[0].strip() for l in m.group(1).strip().split("\n")]

words = block("HW") + block("KW")
sents = block("SENT")
VOICES = ["jf_alpha", "jf_gongitsune", "jf_nezumi", "jf_tebukuro", "jm_kumo"]

def key(text):
    return "-".join(f"{ord(c):x}" for c in text.replace(" ", ""))

pipe = KPipeline(lang_code="j")
OUT = ROOT / "audio"

def trim(a, thr=0.01, pad=1200):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a
    return a[max(0, idx[0] - pad): idx[-1] + pad]

def make(text, voice, path):
    if path.exists():
        return
    parts = []
    for _, _, audio in pipe(text.replace(" ", ""), voice=voice):
        if audio is not None:
            parts.append(audio.numpy() if hasattr(audio, "numpy") else np.asarray(audio))
    if not parts:
        print("  no audio for", text, voice); return
    a = trim(np.concatenate(parts).astype(np.float32))
    wav = path.with_suffix(".wav")
    sf.write(wav, a, 24000)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(wav),
                    "-ac", "1", "-b:a", "48k", str(path)], check=True)
    wav.unlink()

jobs = [(k, v) for v in VOICES for k in kana] + [(t, "jf_alpha") for t in words + sents]
for n, (text, voice) in enumerate(jobs, 1):
    d = OUT / voice
    d.mkdir(parents=True, exist_ok=True)
    make(text, voice, d / f"{key(text)}.mp3")
    if n % 25 == 0 or n == len(jobs):
        print(f"{n}/{len(jobs)}", flush=True)

manifest = {"voices": VOICES, "kana": [key(k) for k in kana],
            "phrases": [key(t) for t in words + sents]}
(OUT / "manifest.json").write_text(json.dumps(manifest), encoding="utf8")
print("Done. Files are in", OUT)
