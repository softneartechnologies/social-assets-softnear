# Reel reel-driver (S2xI4)

Hook #14 The Callout (spoken hook scored: "On 31 December, a frozen driver app costs you every order." → 84.4 STRONG) · keyword `DRIVER` · 6 frames 1080x1920 · music `drive` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | A frozen driver app **costs you every order.** / New Year's Eve: the busiest delivery night of the year. | Delivery owners: on 31 December, a frozen driver app costs you every order. | डिलीवरी बिज़नेस वालों, इकतीस दिसंबर की रात अगर ड्राइवर ऐप अटका, तो हर ऑर्डर लेट। |
| 2 | orders in one night **on two apps** / Company-reported all-time high, 2 January 2026. | Last New Year's Eve, two of India's biggest delivery apps delivered seventy-five lakh orders in one night. | पिछली न्यू ईयर ईव पर, भारत के दो बड़े डिलीवरी ऐप्स ने एक रात में पचहत्तर लाख ऑर्डर डिलीवर किए। |
| 3 | Works **without signal.** / Orders sync when the phone is back online. | Must-have one: the app keeps working without signal, and syncs when the phone is back online. | पहला: नेटवर्क न हो तब भी ऐप चले, और नेटवर्क आते ही सब सिंक हो जाए। |
| 4 | Proof of delivery **in one tap.** / Photo, OTP or signature. No phone calls. | Must-have two: proof of delivery in one tap. Photo, OTP or signature. No phone calls. | दूसरा: डिलीवरी का सबूत एक टैप में। फ़ोटो, OTP या साइन। फ़ोन कॉल की ज़रूरत नहीं। |
| 5 | Drivers see **today's earnings.** / Clear pay, fewer calls to your office. | Must-have three: drivers see what they earned today. Clear pay means fewer calls to your office. | तीसरा: ड्राइवर को आज की कमाई साफ़ दिखे। पैसा साफ़ दिखे, तो ऑफ़िस में फ़ोन कम आते हैं। |
| 6 | Comment **DRIVER** / Free cost and timeline estimate for your driver app. | Comment DRIVER. At Softnear, we build driver apps that hold up on the busiest night. | कमेंट करो DRIVER। Softnear में हम ऐसे ड्राइवर ऐप बनाते हैं जो सबसे बिज़ी रात में भी चलें। |

## Record it yourself (face to camera)

Each voiceover line is one short spoken sentence or two, so it can be read straight to a phone camera. Hook: say frame 1 in the first 2 seconds, looking into the lens, no intro. Then one line per cut. End on the keyword. Hindi and English versions both work; Instagram and Facebook use Hindi, LinkedIn English.

## Beat sheet (English VO, `beats.py`)

```
BEAT SHEET  ·  92 words  ·  ~33.5s at 165 wpm
========================================================================
  0:00.0   4.7s  HOOK    Delivery owners: on 31 December, a frozen driver app costs you every order.
                         ^ hook runs 4.7s, past the 3s mark
                         ^ 4.7s on one beat
  0:04.7   6.2s          Last New Year's Eve, two of India's biggest delivery apps delivered seventy-five lakh orders in one night.
                         ^ 6.2s on one beat
  0:10.9   5.8s  MID     Must-have one: the app keeps working without signal, and syncs when the phone is back online.
                         ^ 5.8s on one beat
  0:16.7   2.9s          Must-have two: proof of delivery in one tap.
  0:19.6   2.5s          Photo, OTP or signature. No phone calls.
  0:22.2   2.9s          Must-have three: drivers see what they earned today.
  0:25.1   3.6s          Clear pay means fewer calls to your office. Comment DRIVER.
  0:28.7   4.7s  CTA     At Softnear, we build driver apps that hold up on the busiest night.
                         ^ 4.7s on one beat
------------------------------------------------------------------------
  - Beat 1 takes 4.7s to say. Cut it to 8 words or fewer, or the hook lands after the decision has been made.
  - Beat(s) 1, 2, 3, 8 run past 4s. Either split the line or change what is on screen inside it. A static frame is where people leave.
  - Beats 3-5 have nothing concrete in them. Put a number, a name or a price in one of them.
  - Loops: the last beat repeats "driver" from the hook. Second watches are free reach.
```

## Files

- `reel-hi.mp4` (Hindi VO + music: Instagram, Facebook) and `reel-en.mp4` (English VO + music: LinkedIn), built 18 Dec 2026 with `_system/tts.py` (Kokoro: Hindi hm_omega, English am_michael). `reel.mp4` is the music-only cut: never post it.
- To swap in a human voice: drop `01.mp3`..`06.mp3` into `vo/hi` or `vo/en` and run
  `python3 _system/build_vo.py 2026-12/week-12-21/reel-driver 2026-12/week-12-21/reel-driver/vo/hi 2026-12/week-12-21/reel-driver/reel-hi.mp4 --style drive` (same for `en`).
