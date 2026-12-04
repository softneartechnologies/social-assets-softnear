# Reel reel-clinic (S10xI7)

Hook #19 The Deadline scored 62.4 OK · keyword `CLINIC` · 6 frames 1080x1920 · music `uplift` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | Google updates in December. **Is your clinic page ready?** / Patients ask whole questions now. | Google updates in December. Your clinic page must answer whole questions before then. | गूगल दिसंबर में अपडेट हो रहा है। उससे पहले आपके क्लिनिक का पेज पूरे सवालों का जवाब दे। |
| 2 | Not "dentist". **"Dentist open Sunday near me?"** / Google: this update is about longer questions. | Patients don't type dentist anymore. They ask, which dentist near me is open on Sunday? Google says this update is about exactly these longer questions. | पेशेंट अब सिर्फ़ डेंटिस्ट नहीं लिखते। वो पूछते हैं, संडे को पास में कौन सा डेंटिस्ट खुला है? गूगल के मुताबिक़ ये अपडेट ऐसे ही लंबे सवालों के बारे में है। |
| 3 | One page **per treatment.** / What it is, who does it, how long it takes. | Fix one: one page per treatment. What it is, which doctor does it, how long it takes. | पहला: हर ट्रीटमेंट का अलग पेज। क्या है, कौन सा डॉक्टर करता है, कितना टाइम लगता है। |
| 4 | Same timings, address, **doctors. Everywhere.** / Website and Google profile match. | Fix two: the same timings, address and doctors on your website and your Google profile. | दूसरा: टाइमिंग, एड्रेस और डॉक्टर की जानकारी, वेबसाइट और गूगल प्रोफ़ाइल पर एक जैसी। |
| 5 | Answer what patients **ask at reception.** / Insurance, parking, Sunday hours. | Fix three: answer the questions patients ask at your front desk. Insurance, parking, Sunday hours. | तीसरा: जो सवाल पेशेंट रिसेप्शन पर पूछते हैं, उनका जवाब पेज पर। इंश्योरेंस, पार्किंग, संडे टाइमिंग। |
| 6 | Comment **CLINIC** / Free 20-minute call on your clinic's Google search. | Comment CLINIC. At Softnear, we make clinics easy to find for the questions patients really ask. | कमेंट करो CLINIC। Softnear में हम क्लिनिक को उन सवालों पर ढूंढने लायक बनाते हैं, जो पेशेंट सच में पूछते हैं। |

## Files

- `reel.mp4`: music-only cut (render.py, 3.2 s per frame). **Not final**: every reel needs a voiceover.
- Voiceover not generated this run: Bloom balance was 0.21 credits on 2026-12-04, and no other TTS is reachable from the cloud run.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-12/week-12-07/reel-clinic/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-12/week-12-07/reel-clinic 2026-12/week-12-07/reel-clinic/vo/hi 2026-12/week-12-07/reel-clinic/reel-hi.mp4 --style uplift
python3 _system/build_vo.py 2026-12/week-12-07/reel-clinic 2026-12/week-12-07/reel-clinic/vo/en 2026-12/week-12-07/reel-clinic/reel-en.mp4 --style uplift
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
