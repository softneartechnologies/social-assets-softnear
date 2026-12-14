# Reel reel-scripts (S11xI8)

Hook #2 Negative Command scored 92.6 STRONG · keyword `CLEANUP` · 6 frames 1080x1920 · music `drive` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | Stop adding apps. **Delete what the old ones left.** / Uninstalled apps can leave code behind. | Stop adding Shopify apps. First, delete the code the old ones left behind. | नए Shopify ऐप्स जोड़ना बंद करो। पहले पुराने ऐप्स का छोड़ा हुआ कोड हटाओ। |
| 2 | Storefront script tags **stop running.** / From Shopify's own deprecation notice. | On the first of March 2027, Shopify stops running script tags on storefronts. Anything still loading that way stops working. | 1 मार्च 2027 से Shopify स्टोरफ़्रंट पर script tags चलना बंद कर देगा। जो कुछ उस तरीके से लोड हो रहा है, वो काम करना बंद कर देगा। |
| 3 | 53% of stores still load **leftover app code** / 1,495 stores, scanned by an app developer. | One audit of about fifteen hundred stores found more than half still load code from apps they no longer use. | करीब पंद्रह सौ स्टोर्स के एक ऑडिट में आधे से ज़्यादा स्टोर अब भी उन ऐप्स का कोड लोड कर रहे थे, जो वो इस्तेमाल ही नहीं करते। |
| 4 | List every app, **live or deleted.** / Then find the code each one added to your theme. | Step one: list every app you've installed, live or deleted, and find the code each one added to your theme. | पहला: हर ऐप की लिस्ट बनाओ, चालू या डिलीट किया हुआ, और देखो किसने थीम में क्या कोड डाला। |
| 5 | Remove the dead code. **Move the rest.** / To theme app extensions and web pixels. | Step two: remove what's dead, and move what you still need to theme app extensions or web pixels. Less code to load, and nothing left to break in March. | दूसरा: जो बेकार है उसे हटाओ, और जो चाहिए उसे theme app extensions या web pixels पर ले जाओ। कम कोड लोड होगा, और मार्च में कुछ नहीं टूटेगा। |
| 6 | Comment **CLEANUP** / Free 20-minute call on your store's leftover code. | Comment CLEANUP. At Softnear, we clean up Shopify stores before the deadline does it for you. | कमेंट करो CLEANUP। Softnear में हम आपका Shopify स्टोर डेडलाइन से पहले साफ़ करते हैं। |

## Files

- `reel-hi.mp4` (Hindi VO, Instagram/Facebook) and `reel-en.mp4` (English VO, LinkedIn): voiced with music, built 14 Dec 2026. `reel.mp4` is the old music-only cut, do not use.
- Voice: Kokoro TTS run locally (Hindi hm_omega, English am_michael), clips in vo/hi and vo/en. To use a human or ElevenLabs voice instead, replace the clips and rerun the commands below.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-12/week-12-14/reel-scripts/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-12/week-12-14/reel-scripts 2026-12/week-12-14/reel-scripts/vo/hi 2026-12/week-12-14/reel-scripts/reel-hi.mp4 --style drive
python3 _system/build_vo.py 2026-12/week-12-14/reel-scripts 2026-12/week-12-14/reel-scripts/vo/en 2026-12/week-12-14/reel-scripts/reel-en.mp4 --style drive
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
