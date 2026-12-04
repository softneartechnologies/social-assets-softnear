# Reel reel-wismo (S8xI4)

Hook #21 Mid-Sentence Start scored 55.8 OK · keyword `TRACK` · 6 frames 1080x1920 · music `drive` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | ...and your customer still doesn't know **where the order is.** / December, every day. | ...and your customer still doesn't know where the order is. | ...और कस्टमर को अब भी नहीं पता कि उसका ऑर्डर कहां है। |
| 2 | "Where is my order?" **On repeat.** / WhatsApp, email, calls. Same question. | Where is my order? On WhatsApp, on email, on the phone. All day, all December. | मेरा ऑर्डर कहां है? WhatsApp पर, ईमेल पर, फ़ोन पर। पूरे दिसंबर, दिन भर। |
| 3 | Reads the courier scan. **Drafts the reply.** / Order number, last scan, delivery date. | AI reads the courier tracking and drafts the reply. Order number, last scan, expected delivery. | AI कूरियर की ट्रैकिंग पढ़ता है और जवाब ड्राफ्ट करता है। ऑर्डर नंबर, लास्ट स्कैन, डिलीवरी की तारीख। |
| 4 | Delays and refunds: **your team decides.** / No promise the tracking can't back. | Delays, refunds, lost parcels? Your team decides. The AI never promises a date it can't see. | डिले, रिफ़ंड, खोया पार्सल? फ़ैसला आपकी टीम का। AI वो तारीख नहीं बताता, जो उसे दिखती नहीं। |
| 5 | Keeps the **hard conversations.** / The easy questions get answered first. | Your team keeps the hard conversations. The easy questions get answered first. | मुश्किल बातें आपकी टीम के पास। आसान सवालों का जवाब पहले। |
| 6 | Comment **TRACK** / Free 20-minute call on your order-status messages. | Comment TRACK. At Softnear, we build AI that answers where is my order, with your team in charge. | कमेंट करो TRACK। Softnear में हम ऐसा AI बनाते हैं, जो बताए ऑर्डर कहां है, और कंट्रोल आपकी टीम के पास। |

## Files

- `reel.mp4`: music-only cut (render.py, 3.2 s per frame). **Not final**: every reel needs a voiceover.
- Voiceover not generated this run: Bloom balance was 0.21 credits on 2026-12-04, and no other TTS is reachable from the cloud run.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-12/week-12-07/reel-wismo/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-12/week-12-07/reel-wismo 2026-12/week-12-07/reel-wismo/vo/hi 2026-12/week-12-07/reel-wismo/reel-hi.mp4 --style drive
python3 _system/build_vo.py 2026-12/week-12-07/reel-wismo 2026-12/week-12-07/reel-wismo/vo/en 2026-12/week-12-07/reel-wismo/reel-en.mp4 --style drive
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
