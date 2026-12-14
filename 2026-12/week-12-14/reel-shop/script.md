# Reel reel-shop (S5xI8)

Hook #13 Before And After scored 81.6 STRONG · keyword `WEBSITE` · 6 frames 1080x1920 · music `warm` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | Before: holiday hours **on a paper notice.** / After: on Google and on your website. | Before: your Christmas and New Year hours on a paper notice on the shutter. After: on Google and on your website. | पहले: क्रिसमस और न्यू ईयर की टाइमिंग, शटर पर चिपका एक काग़ज़। अब: गूगल पर और आपकी वेबसाइट पर। |
| 2 | Customers check **online first.** / Open today? Offer on? In stock? | Before anyone walks in, they check online. Are you open today? Is the offer on? Is it in stock? | दुकान आने से पहले लोग ऑनलाइन चेक करते हैं। आज खुला है? ऑफ़र चल रहा है? माल है? |
| 3 | This week's hours, **on the home page.** / The same as your Google profile. | Fix one: this week's hours on your home page, the same as on your Google profile. | पहला: इस हफ़्ते की टाइमिंग होम पेज पर, और वही गूगल प्रोफ़ाइल पर। |
| 4 | The offer, **with a WhatsApp button.** / "Is this in stock?" in one tap. | Fix two: the offer, with a WhatsApp button, so is this in stock is one tap away. | दूसरा: ऑफ़र के साथ WhatsApp बटन, ताकि 'ये है क्या?' एक टैप में पूछ सकें। |
| 5 | Map, phone, parking. **One screen.** / Fast on a phone, on mobile data. | Fix three: map, phone number and parking on one screen, fast on a phone. | तीसरा: मैप, फ़ोन नंबर और पार्किंग, एक ही स्क्रीन पर, फ़ोन पर फटाफट खुले। |
| 6 | Comment **WEBSITE** / Free 20-minute call on your shop's website. | Comment WEBSITE. At Softnear, we design shop websites customers check before they visit. | कमेंट करो WEBSITE। Softnear में हम ऐसी वेबसाइट बनाते हैं, जो कस्टमर दुकान आने से पहले देखें। |

## Files

- `reel-hi.mp4` (Hindi VO, Instagram/Facebook) and `reel-en.mp4` (English VO, LinkedIn): voiced with music, built 14 Dec 2026. `reel.mp4` is the old music-only cut, do not use.
- Voice: Kokoro TTS run locally (Hindi hm_omega, English am_michael), clips in vo/hi and vo/en. To use a human or ElevenLabs voice instead, replace the clips and rerun the commands below.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-12/week-12-14/reel-shop/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-12/week-12-14/reel-shop 2026-12/week-12-14/reel-shop/vo/hi 2026-12/week-12-14/reel-shop/reel-hi.mp4 --style warm
python3 _system/build_vo.py 2026-12/week-12-14/reel-shop 2026-12/week-12-14/reel-shop/vo/en 2026-12/week-12-14/reel-shop/reel-en.mp4 --style warm
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
