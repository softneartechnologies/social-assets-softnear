# Reel reel-nursery (S5xI2)

Hook #11 Numbered With A Favourite scored 55.6 OK · keyword `NURSERY` · 6 frames 1080x1920 · music `uplift` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | 3 things parents check on your website. **Number 3 decides the visit.** / Delhi nursery forms close on 28 December. | Three things parents check on your preschool website. Number three decides whether they visit. | पेरेंट्स आपकी प्रीस्कूल वेबसाइट पर तीन चीज़ें देखते हैं। तीसरी तय करती है कि वो विज़िट करेंगे या नहीं। |
| 2 | Forms close **28 December.** / First list on 20 January 2027 (DoE). | In Delhi, nursery forms for next year close on the twenty-eighth of December. Parents are comparing schools on their phones right now. | दिल्ली में नर्सरी फ़ॉर्म 28 दिसंबर तक हैं। पेरेंट्स अभी फ़ोन पर स्कूल कंपेयर कर रहे हैं। |
| 3 | Dates and documents, **not in a PDF.** / Readable on a phone. | One: admission dates and the document list on the page itself, not inside a PDF. | एक: एडमिशन की तारीख़ें और डॉक्यूमेंट लिस्ट पेज पर ही, PDF के अंदर नहीं। |
| 4 | Real photos **of real classrooms.** / Not stock photos of somebody else's kids. | Two: real photos of your classrooms, not stock photos. | दो: आपकी असली क्लासरूम की फ़ोटो, स्टॉक फ़ोटो नहीं। |
| 5 | A visit button **that works.** / Pick a slot, or WhatsApp the office. | Three: a visit button that works. Pick a slot, or message the office on WhatsApp. That's the one that decides the visit. | तीन: विज़िट का बटन जो सच में काम करे। स्लॉट चुनो या ऑफ़िस को WhatsApp करो। यही तय करता है कि पेरेंट्स आएंगे। |
| 6 | Comment **NURSERY** / Free 20-minute call on your admission page. | Comment NURSERY. At Softnear, we design school websites parents can use on a phone. | कमेंट करो NURSERY। Softnear में हम ऐसी स्कूल वेबसाइट बनाते हैं, जो पेरेंट्स फ़ोन पर आसानी से इस्तेमाल करें। |

## Files

- `reel.mp4`: music-only cut (render.py, 3.2 s per frame). **Not final**: every reel needs a voiceover.
- Voiceover not generated this run: Bloom balance was 0.2115 credits on 2026-12-11, and no other TTS is reachable from the cloud run.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-12/week-12-14/reel-nursery/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-12/week-12-14/reel-nursery 2026-12/week-12-14/reel-nursery/vo/hi 2026-12/week-12-14/reel-nursery/reel-hi.mp4 --style uplift
python3 _system/build_vo.py 2026-12/week-12-14/reel-nursery 2026-12/week-12-14/reel-nursery/vo/en 2026-12/week-12-14/reel-nursery/reel-en.mp4 --style uplift
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
