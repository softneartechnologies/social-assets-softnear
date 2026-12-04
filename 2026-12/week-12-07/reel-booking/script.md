# Reel reel-booking (S9xI6)

Hook #26 The Superlative scored 75.1 STRONG · keyword `BOOKING` · 6 frames 1080x1920 · music `warm` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | The fastest way to lose a New Year booking? **A slow booking page.** / Guests book on a phone. | The fastest way to lose your New Year booking is a slow booking page. | न्यू ईयर की बुकिंग खोने का सबसे तेज़ तरीका? धीमा बुकिंग पेज। |
| 2 | ~40% above regular room rates / Scapia data, 2026 season forecast. | Christmas and New Year room rates are running about forty percent above regular dates. Guests paying more check everything twice. | क्रिसमस और न्यू ईयर पर रूम रेट आम दिनों से करीब 40 परसेंट ज़्यादा हैं। ज़्यादा पैसे देने वाला गेस्ट हर चीज़ दो बार चेक करता है। |
| 3 | Dates first. **Total price next.** / Taxes included. No surprise at the end. | Fix one: dates first, then the total price with taxes. No surprise at the end. | पहला: पहले तारीख, फिर टैक्स के साथ पूरा प्राइस। आख़िर में कोई सरप्राइज़ नहीं। |
| 4 | Real photos of **the room they'll get.** / Not just the lobby. | Fix two: real photos of the room they'll get. Not just the lobby. | दूसरा: उसी रूम की असली फ़ोटो, जो गेस्ट को मिलेगा। सिर्फ़ लॉबी नहीं। |
| 5 | UPI, card, or **a WhatsApp button.** / Let them pay, or ask first. | Fix three: UPI or card on one screen, and a WhatsApp button for the guest who wants to ask first. | तीसरा: एक ही स्क्रीन पर UPI या कार्ड, और WhatsApp बटन, उस गेस्ट के लिए जो पहले पूछना चाहता है। |
| 6 | Comment **BOOKING** / Free 20-minute call on your hotel booking page. | Comment BOOKING. At Softnear, we design booking pages guests finish on a phone. | कमेंट करो BOOKING। Softnear में हम ऐसे बुकिंग पेज डिज़ाइन करते हैं, जो गेस्ट फ़ोन पर पूरे करें। |

## Files

- `reel.mp4`: music-only cut (render.py, 3.2 s per frame). **Not final**: every reel needs a voiceover.
- Voiceover not generated this run: Bloom balance was 0.21 credits on 2026-12-04, and no other TTS is reachable from the cloud run.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-12/week-12-07/reel-booking/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-12/week-12-07/reel-booking 2026-12/week-12-07/reel-booking/vo/hi 2026-12/week-12-07/reel-booking/reel-hi.mp4 --style warm
python3 _system/build_vo.py 2026-12/week-12-07/reel-booking 2026-12/week-12-07/reel-booking/vo/en 2026-12/week-12-07/reel-booking/reel-en.mp4 --style warm
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
