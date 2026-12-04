# Reel reel-school (S3xI2)

Hook #20 Permission scored 72.1 STRONG · keyword `UPDATE` · 6 frames 1080x1920 · music `uplift` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | You don't need a new website. **You need one you can edit.** / The CBSE date sheet is out. | You don't need a new school website. You need one your office can edit. | आपको नई स्कूल वेबसाइट नहीं चाहिए। ऐसी वेबसाइट चाहिए, जिसे आपका ऑफ़िस ख़ुद एडिट कर सके। |
| 2 | Board exams from **16 February.** / Practicals from 1 January for most schools. | CBSE board exams start on the sixteenth of February. Practicals start in January. Parents check your website for every date. | CBSE बोर्ड एग्ज़ाम 16 फ़रवरी से हैं। प्रैक्टिकल जनवरी से। पेरेंट्स हर तारीख आपकी वेबसाइट पर देखते हैं। |
| 3 | Every notice waits **for "the website guy".** / Date sheets, circulars, holiday lists. | But every notice waits for the website guy. Date sheets, circulars, holiday lists. | पर हर नोटिस वेबसाइट वाले भैया का इंतज़ार करता है। डेट शीट, सर्कुलर, छुट्टियों की लिस्ट। |
| 4 | Your office posts it, **in a simple CMS.** / Like attaching a file to an email. | The fix is a simple CMS. Your office posts the notice, like attaching a file to an email. | हल है एक आसान CMS। आपका ऑफ़िस नोटिस ख़ुद डालता है, जैसे ईमेल में फ़ाइल अटैच करते हैं। |
| 5 | Staff post. **The principal approves.** / Nothing goes live by mistake. | Staff post, the principal approves. Nothing goes live by mistake. | स्टाफ़ डालता है, प्रिंसिपल अप्रूव करते हैं। ग़लती से कुछ लाइव नहीं होता। |
| 6 | Comment **UPDATE** / Free 20-minute call on your school website. | Comment UPDATE. At Softnear, we build school websites your office can update on its own. | कमेंट करो UPDATE। Softnear में हम ऐसी स्कूल वेबसाइट बनाते हैं, जिसे आपका ऑफ़िस ख़ुद अपडेट कर सके। |

## Files

- `reel.mp4`: music-only cut (render.py, 3.2 s per frame). **Not final**: every reel needs a voiceover.
- Voiceover not generated this run: Bloom balance was 0.21 credits on 2026-12-04, and no other TTS is reachable from the cloud run.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-12/week-12-07/reel-school/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-12/week-12-07/reel-school 2026-12/week-12-07/reel-school/vo/hi 2026-12/week-12-07/reel-school/reel-hi.mp4 --style uplift
python3 _system/build_vo.py 2026-12/week-12-07/reel-school 2026-12/week-12-07/reel-school/vo/en 2026-12/week-12-07/reel-school/reel-en.mp4 --style uplift
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
