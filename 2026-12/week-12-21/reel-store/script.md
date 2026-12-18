# Reel reel-store (S6xI8)

Hook #23 The Statistic (spoken hook scored: "60% of stores were never recommended by AI. If you sell online, check yours tonight." → 70.0 STRONG) · keyword `PRODUCT` · 6 frames 1080x1920 · music `drive` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | of stores were **never recommended** by AI / 9,720 stores, 58,320 AI shopping queries (Recomaze study). | Sixty percent of stores were never recommended by AI. If you sell online, check yours tonight. | साठ परसेंट स्टोर्स को AI ने कभी रिकमेंड नहीं किया। ऑनलाइन बेचते हो, तो आज रात अपना स्टोर चेक करो। |
| 2 | Shoppers now **ask AI** what to buy. / Orders from AI channels grew 6.6x over BFCM (Shopify). | This Christmas, more shoppers ask AI what to buy. And the AI picks the store. | इस क्रिसमस, कस्टमर AI से पूछ रहे हैं कि क्या खरीदें। और स्टोर AI चुनता है। |
| 3 | Not the biggest store. **The clearest one.** / Product data an AI can read and trust. | It doesn't pick the biggest store. It picks the one whose product pages it can read. | AI सबसे बड़ा स्टोर नहीं चुनता। वो स्टोर चुनता है जिसका प्रोडक्ट पेज वो पढ़ सके। |
| 4 | Say what it is. **Say who it's for.** / Plain titles. Size, material, fit filled in. | Fix one: a plain title that says what it is and who it's for, with size, material and fit filled in. | पहला: सीधा टाइटल, क्या है और किसके लिए है। साइज़, मटीरियल और फिट, सब भरा हुआ। |
| 5 | Say where it **doesn't fit.** / Honest use. A description on every photo. | Fix two: say where it fits and where it doesn't, and describe every photo. | दूसरा: बताइए ये कहां काम आता है और कहां नहीं। और हर फ़ोटो का डिस्क्रिप्शन लिखिए। |
| 6 | Comment **PRODUCT** / Free 20-minute call on your product pages. | Comment PRODUCT. At Softnear, we build store pages that people, and AI, can read. | कमेंट करो PRODUCT। Softnear में हम ऐसे स्टोर पेज बनाते हैं जो कस्टमर भी समझें, और AI भी। |

## Record it yourself (face to camera)

Each voiceover line is one short spoken sentence or two, so it can be read straight to a phone camera. Hook: say frame 1 in the first 2 seconds, looking into the lens, no intro. Then one line per cut. End on the keyword. Hindi and English versions both work; Instagram and Facebook use Hindi, LinkedIn English.

## Beat sheet (English VO, `beats.py`)

```
BEAT SHEET  ·  96 words  ·  ~34.9s at 165 wpm
========================================================================
  0:00.0   3.3s  HOOK    Sixty percent of stores were never recommended by AI.
                         ^ hook runs 3.3s, past the 3s mark
  0:03.3   2.5s          If you sell online, check yours tonight.
  0:05.8   3.3s          This Christmas, more shoppers ask AI what to buy.
  0:09.1   2.2s          And the AI picks the store.
  0:11.3   2.2s          It doesn't pick the biggest store.
  0:13.4   3.6s          It picks the one whose product pages it can read.
  0:17.1   7.6s  MID     Fix one: a plain title that says what it is and who it's for, with size, material and fit filled in.
                         ^ 7.6s on one beat
  0:24.7   5.1s          Fix two: say where it fits and where it doesn't, and describe every photo.
                         ^ 5.1s on one beat
  0:29.8   0.7s          Comment PRODUCT.
  0:30.6   4.4s  CTA     At Softnear, we build store pages that people, and AI, can read.
                         ^ 4.4s on one beat
------------------------------------------------------------------------
  - Beat 1 takes 3.3s to say. Cut it to 8 words or fewer, or the hook lands after the decision has been made.
  - Beat 1 has no number and no name in it. Hooks without something checkable are the ones that get scrolled.
  - Beat(s) 7, 8, 10 run past 4s. Either split the line or change what is on screen inside it. A static frame is where people leave.
  - Beats 4-6 have nothing concrete in them. Put a number, a name or a price in one of them.
  - Loops: the last beat repeats "ai" from the hook. Second watches are free reach.
```

## Files

- `reel-hi.mp4` (Hindi VO + music: Instagram, Facebook) and `reel-en.mp4` (English VO + music: LinkedIn), built 18 Dec 2026 with `_system/tts.py` (Kokoro: Hindi hm_omega, English am_michael). `reel.mp4` is the music-only cut: never post it.
- To swap in a human voice: drop `01.mp3`..`06.mp3` into `vo/hi` or `vo/en` and run
  `python3 _system/build_vo.py 2026-12/week-12-21/reel-store 2026-12/week-12-21/reel-store/vo/hi 2026-12/week-12-21/reel-store/reel-hi.mp4 --style drive` (same for `en`).
