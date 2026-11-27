# Reel reel-venue (S8xI6)

Hook #17 Head To Head scored 56.0 OK (spoken); on-screen version 79.3 STRONG · keyword `VENUE` · 6 frames 1080x1920 · music `warm` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | Form vs WhatsApp. **First reply wins.** / Wedding season is on. | Form or WhatsApp? The first reply wins the wedding. | फ़ॉर्म या WhatsApp? शादी की बुकिंग पहले जवाब से मिलती है। |
| 2 | "Is 12 December free?" **Again.** / Date, guests, rooms, parking. All day. | Is the twelfth free? Guests? Rooms? Parking? All day long. And couples book whoever replies first. | 12 तारीख फ्री है? गेस्ट? रूम? पार्किंग? दिन भर। और कपल उसी को चुनते हैं, जो पहले जवाब दे। |
| 3 | Checks the calendar. **Drafts the reply.** / Date, hall, capacity, rooms. | AI checks your booking calendar and drafts the reply. | AI आपका बुकिंग कैलेंडर चेक करता है, और जवाब ड्राफ्ट करता है। |
| 4 | Rates and holds: **your team approves.** / Nothing is promised without you. | Rates and date holds? Your team approves before anything is sent. | रेट और डेट होल्ड? भेजने से पहले आपकी टीम अप्रूव करती है। |
| 5 | Keeps the **site visits.** / And the calls that close the booking. | Your team keeps the site visits, and the calls that close the booking. | साइट विज़िट और बुकिंग पक्की करने वाली कॉल, आपकी टीम के पास। |
| 6 | Comment **VENUE** / Free 20-minute call on your WhatsApp enquiries. | Comment VENUE. At Softnear, we build AI that drafts the reply while you're busy. | कमेंट करो VENUE। Softnear में हम ऐसा AI बनाते हैं, जो बिज़ी टाइम में जवाब ड्राफ्ट करे। |

## Files

- `reel.mp4`: music-only cut (render.py, 3.2 s per frame). **Not final**: every reel needs a voiceover.
- Voiceover not generated this run: Bloom balance was 0.21 credits on 2026-11-27, and the cloud run cannot download Bloom audio.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-11/week-11-30/reel-venue/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-11/week-11-30/reel-venue 2026-11/week-11-30/reel-venue/vo/hi 2026-11/week-11-30/reel-venue/reel-hi.mp4 --style warm
python3 _system/build_vo.py 2026-11/week-11-30/reel-venue 2026-11/week-11-30/reel-venue/vo/en 2026-11/week-11-30/reel-venue/reel-en.mp4 --style warm
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
