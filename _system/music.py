#!/usr/bin/env python3
"""Original motivational music bed for every Softnear reel or video (no samples, no copyright risk).

    python3 _system/music.py OUT.wav --duration 20.5 --cues 0,3.4,6.8 [--style uplift|drive|warm] [--seed 7]
    python3 _system/music.py OUT.wav --duration 20.5 --cues ... --voice VO.wav   # mix a voice on top, music ducked

--cues   scene-change times in seconds: each gets a whoosh, the first an impact, and the last a lift
--style  uplift: 104 BPM, I-V-vi-IV piano/pad + arps, builds to a full drop (default, motivational)
         drive:  118 BPM, four-on-the-floor, punchier (tech, speed, "we ship fast")
         warm:    92 BPM, softer pads and keys (people, founder stories, festivals)
--voice  a mono or stereo WAV the length of the reel; the music ducks under it (sidechain style)

Brand rule (2026-11-26): every reel and video gets music. render.py calls this automatically
for every reel; build_vo.py-style voice builds pass the voice track with --voice.
Output: 44.1 kHz stereo WAV, peak -1 dBFS (ffmpeg loudnorm to -14 LUFS happens at mux time).
"""
import argparse, wave
import numpy as np

SR = 44100
STYLES = {
    "uplift": dict(bpm=104, prog=[[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]], roots=[36, 43, 45, 41]),  # C G Am F
    "drive":  dict(bpm=118, prog=[[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]], roots=[45, 41, 36, 43]),  # Am F C G
    "warm":   dict(bpm=92,  prog=[[53, 57, 60, 64], [55, 59, 62], [57, 60, 64], [52, 55, 59]], roots=[41, 43, 45, 40]),  # Fmaj7 G Am Em
}

ap = argparse.ArgumentParser()
ap.add_argument("out"); ap.add_argument("--duration", type=float, required=True)
ap.add_argument("--cues", default="0"); ap.add_argument("--style", default="uplift", choices=STYLES)
ap.add_argument("--seed", type=int, default=7); ap.add_argument("--voice")
A = ap.parse_args()
st = STYLES[A.style]
DUR = A.duration; N = int(DUR * SR)
CUES = sorted(float(c) for c in A.cues.split(",") if c.strip() != "")
rng = np.random.default_rng(A.seed)
L = np.zeros(N); R = np.zeros(N)


def add(sig, t0, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i >= N or i + len(sig) <= 0: return
    a = max(0, -i); i = max(i, 0); j = min(N, i + len(sig) - a)
    s = sig[a:a + j - i] * gain
    L[i:j] += s * np.sqrt(.5 * (1 - pan)); R[i:j] += s * np.sqrt(.5 * (1 + pan))

def tt(d): return np.arange(int(d * SR)) / SR
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def filt(x, lo=None, hi=None):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); g = np.ones_like(f)
    if lo: g *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi: g *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * g, len(x))

def kick(): t = tt(.45); f = 45 + 120 * np.exp(-t * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
def clap():
    t = tt(.25); n = rng.standard_normal(len(t))
    env = np.exp(-t * 26) + .6 * np.exp(-np.maximum(t - .012, 0) * 30) * (t > .012)
    return filt(n * env, 900, 3500) * .9
def hat(open_=False):
    t = tt(.2 if open_ else .06); return filt(rng.standard_normal(len(t)) * np.exp(-t * (18 if open_ else 70)), 6000, 14000) * .35
def pad(ms, d, bright=1.0):
    t = tt(d); s = np.zeros(len(t))
    for m in ms:
        for det in (-.08, .08):
            f = hz(m + det); ph = rng.uniform(0, 6.28)
            s += np.sin(2 * np.pi * f * t + ph) + .3 * bright * np.sin(4 * np.pi * f * t) + .1 * bright * np.sin(6 * np.pi * f * t)
    return s * np.minimum(1, t / .4) * np.minimum(1, (d - t) / .4) / (len(ms) * 2)
def piano(m, d=1.2):
    t = tt(d); f = hz(m)
    s = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (2.5 + 2 * k)) for k, a in ((1, 1), (2, .45), (3, .2), (4, .1)))
    return s * np.minimum(1, t / .004)
def pluck(m, d=.45):
    t = tt(d); f = hz(m)
    return (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) * np.exp(-t * 12)) * np.exp(-t * 7) * np.minimum(1, t / .003)
def bass(m, d):
    t = tt(d); f = hz(m)
    return (np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t)) * np.minimum(1, t / .01) * np.exp(-t * 2) * np.minimum(1, (d - t) / .05)
def impact():
    t = tt(2.0); f = 30 + 80 * np.exp(-t * 9)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.4) + filt(rng.standard_normal(len(t)), hi=1800) * np.exp(-t * 9) * .6
def riser(d):
    t = tt(d); x = filt(rng.standard_normal(len(t)), 1500, 9000) * (t / d) ** 2.2
    return x * .5 + .2 * np.sin(2 * np.pi * (220 * t + 600 * t * t / d)) * (t / d) ** 2
def whoosh(d=.45):
    t = tt(d); return filt(rng.standard_normal(len(t)), 400, 5000) * np.sin(np.pi * t / d) ** 2 * .55
def chime(ms):
    out = np.zeros(int(2.0 * SR))
    for k, m in enumerate(ms):
        t = tt(1.4); f = hz(m)
        d = (np.sin(2 * np.pi * f * t) * np.exp(-t * 3.5) + .4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 8)) * .3
        i = int(k * .07 * SR); out[i:i + len(d)] += d[:len(out) - i]
    return out

# ---------- arrangement: intro (keys + pad) -> build (bass, hats) -> full (drums, arps) -> outro ----------
B = 60 / st["bpm"]; bar = 4 * B
build_at = min(2 * bar, DUR * .2)          # bass + hats come in
full_at = min(4 * bar, DUR * .35)          # the drop: kick, clap, arps
end_at = DUR - min(2 * bar, 3.0)           # outro: drums out, pad + chime
add(riser(min(1.6, full_at)), full_at - min(1.6, full_at), .45)
add(impact(), full_at, .55)
b = 0
while b * bar < DUR:
    t0 = b * bar; ch = st["prog"][b % 4]; root = st["roots"][b % 4]
    add(pad(ch, bar + .4, .7 if t0 < full_at else 1.0), t0, .17)
    for q in range(4):
        if t0 + q * B < end_at or q == 0:
            add(piano(ch[q % len(ch)] + 12, B * 2), t0 + q * B, .12 if t0 < full_at else .08, (-.25, .25)[q % 2])
    if t0 >= build_at and t0 < end_at:
        for e in range(8): add(bass(root, B / 2 * .95), t0 + e * B / 2, .3 if t0 >= full_at else .18)
        for e in range(8): add(hat(e % 2 == 1), t0 + e * B / 2, .45 if t0 >= full_at else .25)
    if t0 >= full_at and t0 < end_at:
        for q in range(4):
            if A.style == "drive" or q in (0, 2): add(kick(), t0 + q * B, .55)
        add(clap(), t0 + B, .33); add(clap(), t0 + 3 * B, .33)
        arp = [ch[0] + 24, ch[1] + 12, ch[2] + 12, ch[1] + 24]
        for s16 in range(8): add(pluck(arp[s16 % 4]), t0 + s16 * B / 2, .12, (-.35, .35)[s16 % 2])
    b += 1

# ---------- sound design on the cues ----------
if CUES:
    add(impact(), CUES[0], .5)
    for c in CUES[1:]: add(whoosh(), c - .3, .55)
    if len(CUES) > 1: add(riser(1.0), CUES[-1] - 1.0, .3)
r = STYLES[A.style]["prog"][0]
add(chime([r[0] + 12, r[1] + 12, r[2] + 12, r[0] + 24]), max(0, end_at), .55)
add(pad([m - 12 for m in r] + r, DUR - end_at + .5), max(0, end_at - .2), .22)

# ---------- master ----------
def reverb(x, seed):
    g = np.random.default_rng(seed); n = int(1.6 * SR); t = np.arange(n) / SR
    ir = g.standard_normal(n) * np.exp(-t / .4); ir[:int(.01 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
    m = 1 << int(np.ceil(np.log2(len(x) + n)))
    return np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[:len(x)]
L = L + .2 * reverb(L, 1); R = R + .2 * reverb(R, 2)
ta = np.arange(N) / SR
env = np.minimum(1, ta / .15) * np.minimum(1, (DUR - ta) / 1.5)
bed = np.stack([L, R], 1) * env[:, None]
bed = np.tanh(bed / (np.abs(bed).max() + 1e-9) * 1.5) / np.tanh(1.5)
mix = bed
if A.voice:
    with wave.open(A.voice) as f:
        v = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(float) / 32768
        if f.getnchannels() == 2: v = v.reshape(-1, 2).mean(1)
        if f.getframerate() != SR:
            v = np.interp(np.arange(int(len(v) * SR / f.getframerate())) * f.getframerate() / SR, np.arange(len(v)), v)
    voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]
    voice /= np.abs(voice).max() + 1e-9
    win = int(.05 * SR); ve = np.convolve(np.abs(voice), np.ones(win) / win, "same")
    ve = np.convolve((ve > .02).astype(float), np.ones(int(.3 * SR)) / int(.3 * SR), "same")
    duck = 1 - .7 * np.clip(ve * 1.5, 0, 1)                 # music at ~30% under the voice
    mix = bed * .45 * duck[:, None] + voice[:, None] * .9
mix = mix / (np.abs(mix).max() + 1e-9) * .89
with wave.open(A.out, "wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
    f.writeframes((mix * 32767).astype(np.int16).tobytes())
print("music", A.style, round(DUR, 2), "s ->", A.out)
