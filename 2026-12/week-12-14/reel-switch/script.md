# Reel reel-switch (S9xI1)

Hook #18 Cold Open Demo scored 75.1 STRONG · keyword `SWITCH` · 6 frames 1080x1920 · music `drive` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | Your customer panics at 11 pm. **Can they find the stop switch?** / RBI's draft wants one in every app. | Bank apps: your customer panics at 11 pm. Can they find the stop switch? | बैंक ऐप्स: रात 11 बजे आपका कस्टमर घबराया हुआ है। क्या उसे स्टॉप स्विच मिलेगा? |
| 2 | Safeguards the **customer controls** / | RBI's draft from the 23rd of November proposes an emergency stop switch, limits customers set themselves, and digital channels off by default for new customers. | RBI के 23 नवंबर के ड्राफ़्ट में है: इमरजेंसी स्टॉप स्विच, कस्टमर की अपनी लिमिट, और नए कस्टमर के लिए डिजिटल चैनल शुरू में बंद। |
| 3 | A switch nobody finds **isn't a safeguard.** / Two taps from the home screen. Not five menus deep. | A switch nobody can find isn't a safeguard. Put it two taps from the home screen, not five menus deep. | जो स्विच मिले ही नहीं, वो सेफ़्टी नहीं है। होम स्क्रीन से दो टैप में, पांच मेन्यू के अंदर नहीं। |
| 4 | Set a limit **in plain words.** / "How much can leave my account today?" | Limits in plain words. The customer should see how much can leave their account today, and change it in one place. | लिमिट आसान भाषा में। कस्टमर देख सके कि आज अकाउंट से कितना पैसा जा सकता है, और एक ही जगह बदल सके। |
| 5 | Design it now. **Test it with real customers.** / It's a draft. The screens take longer than the rule. | It's a draft, proposed from July 2027. Design it now, and test it with real customers, including the ones who panic. | ये अभी ड्राफ़्ट है, जुलाई 2027 से प्रस्तावित। डिज़ाइन अभी करो, और असली कस्टमर्स के साथ टेस्ट करो, घबराए हुए कस्टमर के साथ भी। |
| 6 | Comment **SWITCH** / Free 20-minute call on your app's safety screens. | Comment SWITCH. At Softnear, we design banking screens customers can use in a panic. | कमेंट करो SWITCH। Softnear में हम ऐसी बैंकिंग स्क्रीन डिज़ाइन करते हैं, जो घबराहट में भी इस्तेमाल हो सकें। |

## Files

- `reel-hi.mp4` (Hindi VO, Instagram/Facebook) and `reel-en.mp4` (English VO, LinkedIn): voiced with music, built 14 Dec 2026. `reel.mp4` is the old music-only cut, do not use.
- Voice: Kokoro TTS run locally (Hindi hm_omega, English am_michael), clips in vo/hi and vo/en. To use a human or ElevenLabs voice instead, replace the clips and rerun the commands below.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-12/week-12-14/reel-switch/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-12/week-12-14/reel-switch 2026-12/week-12-14/reel-switch/vo/hi 2026-12/week-12-14/reel-switch/reel-hi.mp4 --style drive
python3 _system/build_vo.py 2026-12/week-12-14/reel-switch 2026-12/week-12-14/reel-switch/vo/en 2026-12/week-12-14/reel-switch/reel-en.mp4 --style drive
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
