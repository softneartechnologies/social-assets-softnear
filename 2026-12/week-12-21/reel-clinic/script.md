# Reel reel-clinic (S5xI7)

Hook #22 Contrarian Flip (develops the team's 'jaal aur paani' script) (hook scored as "Clinic owners: your website alone won't fill January's 9 am slots." → 79.4 STRONG; the voiceover says "appointment slots") · keyword `CLINIC` · 6 frames 1080x1920 · music `warm` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | Your website alone **won't fill January's slots.** / Yes, we build clinic websites. And we're saying it. | Clinic owners: your website alone won't fill January's appointment slots. And we're the ones who build clinic websites. | क्लिनिक ओनर्स, अकेली वेबसाइट से जनवरी के अपॉइंटमेंट नहीं भरेंगे। और ये हम कह रहे हैं, जो क्लिनिक की वेबसाइट बनाते हैं। |
| 2 | Your website is **a net.** / It catches nothing until it's in the water. | Your website is a net. A net catches nothing until it's in the water. | वेबसाइट मछली पकड़ने का जाल है। जाल कितना भी अच्छा हो, उसे पानी में डालना पड़ता है। |
| 3 | Ads. Google. **Social media.** / Money, time, effort. Run at least one. | The water is in three places. Ads cost money, Google takes time, social media takes effort. | पानी तीन जगह है: एड जहां पैसा लगता है, गूगल जहां टाइम लगता है, और सोशल मीडिया जहां मेहनत लगती है। |
| 4 | Patients search **on their phones.** / Open when? Which doctor? Can I book? | This New Year, patients compare clinics on their phones. When are you open? Which doctor? Can I book? | न्यू ईयर पर लोग हेल्थ चेकअप के लिए फ़ोन पर क्लिनिक ढूंढते हैं। कब खुला है? डॉक्टर कौन है? बुकिंग हो सकती है? |
| 5 | Timings, doctor, **a Book button.** / That's when a visitor becomes a patient. | When they land, show the timings, the doctor and a book button. That's when a visitor becomes a patient. | जब वो वेबसाइट पर आएं, तो टाइमिंग दिखे, डॉक्टर दिखे, बुकिंग का बटन दिखे। तब वो पेशेंट बनते हैं। |
| 6 | Comment **CLINIC** / Free 20-minute call on your clinic's website. | Net and water, you need both. Comment CLINIC, and let's talk. | जाल और पानी, दोनों चाहिए। कमेंट करो CLINIC, बात करते हैं। |

## Record it yourself (face to camera)

Each voiceover line is one short spoken sentence or two, so it can be read straight to a phone camera. Hook: say frame 1 in the first 2 seconds, looking into the lens, no intro. Then one line per cut. End on the keyword. Hindi and English versions both work; Instagram and Facebook use Hindi, LinkedIn English.

## Beat sheet (English VO, `beats.py`)

```
BEAT SHEET  ·  96 words  ·  ~34.9s at 165 wpm
========================================================================
  0:00.0   3.6s  HOOK    Clinic owners: your website alone won't fill January's appointment slots.
                         ^ hook runs 3.6s, past the 3s mark
  0:03.6   2.9s          And we're the ones who build clinic websites.
  0:06.5   1.8s          Your website is a net.
  0:08.4   3.3s          A net catches nothing until it's in the water.
  0:11.6   2.2s          The water is in three places.
  0:13.8   3.6s  MID     Ads cost money, Google takes time, social media takes effort.
  0:17.4   3.3s  MID     This New Year, patients compare clinics on their phones.
  0:20.7   3.3s          When are you open? Which doctor? Can I book?
  0:24.0   4.4s          When they land, show the timings, the doctor and a book button.
                         ^ 4.4s on one beat
  0:28.4   2.5s          That's when a visitor becomes a patient.
  0:30.9   4.0s  CTA     Net and water, you need both. Comment CLINIC, and let's talk.
------------------------------------------------------------------------
  - Beat 1 takes 3.6s to say. Cut it to 8 words or fewer, or the hook lands after the decision has been made.
  - Beat(s) 9 run past 4s. Either split the line or change what is on screen inside it. A static frame is where people leave.
  - Beats 2-4 have nothing concrete in them. Put a number, a name or a price in one of them.
  - Loops: the last beat repeats "clinic" from the hook. Second watches are free reach.
```

## Files

- `reel-hi.mp4` (Hindi VO + music: Instagram, Facebook) and `reel-en.mp4` (English VO + music: LinkedIn), built 18 Dec 2026 with `_system/tts.py` (Kokoro: Hindi hm_omega, English am_michael). `reel.mp4` is the music-only cut: never post it.
- To swap in a human voice: drop `01.mp3`..`06.mp3` into `vo/hi` or `vo/en` and run
  `python3 _system/build_vo.py 2026-12/week-12-21/reel-clinic 2026-12/week-12-21/reel-clinic/vo/hi 2026-12/week-12-21/reel-clinic/reel-hi.mp4 --style warm` (same for `en`).
