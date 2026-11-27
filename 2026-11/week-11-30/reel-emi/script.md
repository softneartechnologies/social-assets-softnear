# Reel reel-emi (S2xI3)

Hook #16 The Verbatim Question scored 77.8 STRONG · keyword `EMI` · 6 frames 1080x1920 · music `uplift` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | "Will my **EMI change?**" / RBI decides on 4 December. | Will my EMI change? Your app should say. | मेरी EMI बदलेगी? आपका ऐप ये बताए। |
| 2 | The question lands **on Saturday.** / Calls, WhatsApp, branch visits. | RBI decides on the fourth of December. If your app can't answer, borrowers call you that weekend. | RBI का फ़ैसला 4 दिसंबर को है। ऐप जवाब नहीं देगा, तो उसी वीकेंड कॉल आएंगे। |
| 3 | Answer it **on the loan screen.** / Fixed or floating. Next EMI. What changes. | Put the answer on the loan screen. Fixed or floating, next EMI, what changes. | जवाब लोन स्क्रीन पर दिखाओ। फ़िक्स्ड या फ़्लोटिंग, अगली EMI, क्या बदलेगा। |
| 4 | One message, **before they ask.** / Sent once your rates are updated. | Send one in-app message before they ask, once your rates are updated. | पूछने से पहले एक इन-ऐप मैसेज भेजो, जैसे ही रेट अपडेट हों। |
| 5 | Support keeps **the real cases.** / Hardship, disputes, restructuring. | Your support team keeps the real cases. Hardship, disputes, restructuring. | आपकी सपोर्ट टीम के पास रहें असली केस। हार्डशिप, डिस्प्यूट, रीस्ट्रक्चरिंग। |
| 6 | Comment **EMI** / Free 20-minute call on your loan app. | Comment EMI. At Softnear, we build loan apps that answer before borrowers ask. | कमेंट करो EMI। Softnear में हम ऐसे लोन ऐप बनाते हैं, जो बॉरोअर के पूछने से पहले जवाब दें। |

## Files

- `reel.mp4`: music-only cut (render.py, 3.2 s per frame). **Not final**: every reel needs a voiceover.
- Voiceover not generated this run: Bloom balance was 0.21 credits on 2026-11-27, and the cloud run cannot download Bloom audio.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-11/week-11-30/reel-emi/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-11/week-11-30/reel-emi 2026-11/week-11-30/reel-emi/vo/hi 2026-11/week-11-30/reel-emi/reel-hi.mp4 --style uplift
python3 _system/build_vo.py 2026-11/week-11-30/reel-emi 2026-11/week-11-30/reel-emi/vo/en 2026-11/week-11-30/reel-emi/reel-en.mp4 --style uplift
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
