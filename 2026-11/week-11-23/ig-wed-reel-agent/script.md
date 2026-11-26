# Reel: "Put AI where you repeat" (S8 AI automations x I1 BFSI)

Target: ops heads, founders and customer-service leads at NBFCs, lenders and insurance agencies in India · keyword `AGENT` · free 20-minute call
Hook: #22 Contrarian Flip, "Don't demo AI. Put it where you repeat." scored 81.4 STRONG (hookscore.py; brand position 3). Beat sheet: `../reel-beats.txt` (~19 s at 165 wpm). Script humanizer: detect.py 73.2 PASS.
1080x1920 · 6 English text frames rendered by `_system/render.py` · on-screen text English in both versions.

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | Put AI where **you repeat.** / Not in a demo. | Don't demo AI. Put it where you repeat. | AI को डेमो में मत लगाओ। वहाँ लगाओ, जहाँ काम बार-बार होता है। |
| 2 | "Where's my loan?" **On WhatsApp.** / The same question, every day. | For lenders, it's one WhatsApp question. Where's my loan? | लेंडर्स के लिए, ये एक WhatsApp सवाल है। मेरा लोन कहाँ है? |
| 3 | Checks your system. **Drafts the reply.** / EMI date, amount due, loan stage. | AI checks your loan system and drafts the EMI reply. | AI आपका लोन सिस्टम चेक करता है, और EMI वाला जवाब ड्राफ्ट करता है। |
| 4 | Money or KYC: **a person approves.** / Before anything is sent. | Money or KYC? A person approves first. | पैसा या KYC? पहले एक इंसान अप्रूव करता है। |
| 5 | Keeps the **hard cases.** / Disputes and anything that needs a human. | Your team keeps the disputes, and the cases that need a human. | आपकी टीम के पास रहते हैं डिस्प्यूट, और वो केस जिनमें इंसान चाहिए। |
| 6 | Comment **AGENT** · Free 20-minute call on your loan or policy desk | Comment AGENT. At Softnear, we put AI where you repeat. | कमेंट करो, AGENT। Softnear में हम AI वहीं लगाते हैं, जहाँ काम बार-बार होता है। |

Other hooks scored: "Lenders, stop buying chatbots. Automate the 'what's my loan status?' reply instead." 78.6 (#2, used 2 weeks ago) · "Nobody tells you the best AI job in lending is the loan status question." 48.1.

## Files

- `reel.mp4`: music-only cut (original uplift track, rebuilt 2026-11-26), 3.2 s per frame. Placeholder until the voiced version is built: every reel needs a voiceover too.
- Voiceover: ElevenLabs v4 "christopher" via Bloom (brand Softnear), generated 2026-11-20. Media IDs in `source/timing.json`. All 6 English clips exist. Hindi clips 01, 02, 04, 05, 06 exist; **Hindi clip 03 is missing** (Bloom credits ran out mid-run). The cloud run cannot download Bloom files (asset host blocked), so the voiced files are not built yet.
- `source/build_vo.py`: builds the voiced reel from the frames + clips, cards timed to each clip.

## Build the voiced versions (team, ~2 minutes)

```bash
# 1. In Bloom (Softnear brand > Audio) generate Hindi clip 03 (text in the table, voice christopher) once credits are topped up.
# 2. Download the clips as vo/hi/01.mp3..06.mp3 and vo/en/01.mp3..06.mp3
python3 _system/build_vo.py 2026-11/week-11-23/ig-wed-reel-agent vo/hi 2026-11/week-11-23/ig-wed-reel-agent/reel-hi.mp4   # voice + music
python3 _system/build_vo.py 2026-11/week-11-23/ig-wed-reel-agent vo/en 2026-11/week-11-23/ig-wed-reel-agent/reel-en.mp4
```
Then replace the media on the IG Wed post in PostDesk with `reel-hi.mp4` before approving.
