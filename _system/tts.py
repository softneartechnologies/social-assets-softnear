#!/usr/bin/env python3
"""Voice a reel with a local TTS (no paid credits, no blocked hosts), then build it with music.

    python3 _system/tts.py <reel dir> [--style uplift|drive|warm] [--lang hi,en]

Reads <reel dir>/vo-hi.txt and vo-en.txt (one line per frame, same order as slide-01.png ...),
writes vo/hi/NN.wav and vo/en/NN.wav, then runs build_vo.py to make reel-hi.mp4 and reel-en.mp4
(voice + ducked music + whoosh per card). Owner rule (2026-12-14): no reel ships without a voice.

Voice: Kokoro TTS (pip install --break-system-packages kokoro-onnx soundfile). Model files come
from GitHub releases (huggingface.co is blocked in the cloud run). Hindi voice 'hm_omega',
English 'am_michael'. If the team drops their own recordings into vo/hi or vo/en (01.mp3 ...),
those are used instead and nothing is synthesized for that language.
"""
import argparse, os, subprocess, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CACHE = Path.home() / ".cache" / "kokoro"
REL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
VOICES = {"hi": ("hm_omega", "hi", 0.95), "en": ("am_michael", "en-us", 1.0)}
# Latin words read badly by the Hindi phonemizer: spell them in Devanagari for the voice only.
TR = [("Softnear", "सॉफ़्टनियर"), ("Shopify", "शॉपिफ़ाई"), ("WhatsApp", "व्हाट्सऐप"), ("Instagram", "इंस्टाग्राम"),
      ("Google", "गूगल"), ("website", "वेबसाइट"), ("WEBSITE", "वेबसाइट"), ("CLEANUP", "क्लीनअप"), ("NURSERY", "नर्सरी"),
      ("SWITCH", "स्विच"), ("RBI", "आर बी आई"), ("PDF", "पी डी एफ"), ("UPI", "यू पी आई"), ("CMS", "सी एम एस"),
      ("script tags", "स्क्रिप्ट टैग्स"), ("theme app extensions", "थीम ऐप एक्सटेंशन्स"), ("web pixels", "वेब पिक्सल्स"), ("AI", "ए आई"),
      ("PRODUCT", "प्रोडक्ट"), ("CLINIC", "क्लिनिक"), ("DRIVER", "ड्राइवर"), ("AGENT", "एजेंट"), ("OTP", "ओ टी पी"), ("EY", "ई वाई")]


def model():
    CACHE.mkdir(parents=True, exist_ok=True)
    for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"):
        if not (CACHE / f).exists():
            print("downloading", f); urllib.request.urlretrieve(REL + f, CACHE / f)
    from kokoro_onnx import Kokoro
    return Kokoro(str(CACHE / "kokoro-v1.0.onnx"), str(CACHE / "voices-v1.0.bin"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("reel"); ap.add_argument("--style", default="uplift"); ap.add_argument("--lang", default="hi,en")
    a = ap.parse_args()
    reel = Path(a.reel); k = None
    for lang in a.lang.split(","):
        out = reel / "vo" / lang; out.mkdir(parents=True, exist_ok=True)
        if not (list(out.glob("*.mp3")) or list(out.glob("*.wav"))):
            lines = [l.strip() for l in (reel / f"vo-{lang}.txt").read_text().splitlines() if l.strip()]
            import soundfile as sf
            k = k or model()
            voice, code, speed = VOICES[lang]
            for i, t in enumerate(lines, 1):
                if lang == "hi":
                    for x, y in TR: t = t.replace(x, y)
                audio, sr = k.create(t, voice=voice, speed=speed, lang=code)
                sf.write(out / f"{i:02d}.wav", audio, sr)
        subprocess.run([sys.executable, str(ROOT / "build_vo.py"), str(reel), str(out), str(reel / f"reel-{lang}.mp4"),
                        "--style", a.style], check=True)
        print("built", reel / f"reel-{lang}.mp4")


if __name__ == "__main__":
    main()
