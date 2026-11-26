#!/usr/bin/env python3
"""Build a voiced reel WITH music from rendered frames and one voiceover clip per frame.

    python3 _system/build_vo.py FRAMES_DIR VO_DIR OUT.mp4 [--style uplift|drive|warm]

FRAMES_DIR holds slide-01.png ... (from render.py); VO_DIR holds 01.mp3 ... (or .wav), one clip
per frame (Bloom/ElevenLabs or a human recording). Each card stays up for its clip plus a short
lead and gap, so the cards change on the voice. Music: _system/music.py, ducked under the voice,
whoosh on every card change. Loudness -14 LUFS for Instagram/Facebook/LinkedIn.
Brand rule (2026-11-26): every reel and video has a voiceover AND music.
"""
import argparse, subprocess, sys, tempfile
from pathlib import Path

LEAD, GAP, TAIL, FADE = 0.25, 0.3, 1.6, 0.35
ROOT = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("frames"); ap.add_argument("vo"); ap.add_argument("out")
ap.add_argument("--style", default="uplift")
a = ap.parse_args()
frames = sorted(Path(a.frames).glob("slide-*.png"))
vo = Path(a.vo)
clips = sorted(vo.glob("*.mp3")) or sorted(vo.glob("*.wav"))
assert frames and len(frames) == len(clips), f"{len(frames)} frames but {len(clips)} clips"
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))
lens = [dur(c) for c in clips]
n = len(frames)
D = [LEAD + l + GAP + (TAIL if i == n - 1 else 0) + (FADE if i < n - 1 else 0) for i, l in enumerate(lens)]
starts, s = [], 0.0
for d in D:
    starts.append(s); s += d - FADE
total = sum(D) - FADE * (n - 1)

with tempfile.TemporaryDirectory() as tmp:
    voice = Path(tmp) / "voice.wav"; music = Path(tmp) / "mix.wav"
    # 1. one mono voice track, each clip at its card start + LEAD
    args, flt = [], []
    for c in clips: args += ["-i", str(c)]
    for i in range(n):
        ms = int((starts[i] + LEAD) * 1000)
        flt.append(f"[{i}:a]aresample=44100,pan=mono|c0=c0,adelay={ms}[v{i}]")
    flt.append("".join(f"[v{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,apad=whole_dur={total:.3f}[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args, "-filter_complex", ";".join(flt), "-map", "[a]",
                    "-t", f"{total:.3f}", "-ac", "1", "-ar", "44100", str(voice)], check=True)
    # 2. music bed with the voice on top (ducked)
    subprocess.run([sys.executable, str(ROOT / "music.py"), str(music), "--duration", f"{total:.3f}",
                    "--cues", ",".join(f"{x:.2f}" for x in starts), "--style", a.style, "--voice", str(voice)], check=True)
    # 3. picture: cards with slide-left crossfades, timed to the voice
    args, flt = [], []
    for f, d in zip(frames, D): args += ["-loop", "1", "-t", f"{d:.3f}", "-i", str(f)]
    prev = "[0:v]"
    for i in range(1, n):
        lab = f"[x{i}]" if i < n - 1 else "[xv]"
        flt.append(f"{prev}[{i}:v]xfade=transition=slideleft:duration={FADE}:offset={starts[i]:.3f}{lab}")
        prev = lab
    flt.append(f"{prev if n > 1 else '[0:v]'}format=yuv420p[v]")
    flt.append(f"[{n}:a]loudnorm=I=-14:TP=-1.5[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args, "-i", str(music), "-filter_complex", ";".join(flt),
                    "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.3f}", "-movflags", "+faststart", a.out], check=True)
print(a.out, round(total, 2), "s")
