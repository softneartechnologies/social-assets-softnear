# Reel reel-aisearch (S10xI8)

Hook #24 The Reveal scored 77.8 STRONG · keyword `FOUND` · 6 frames 1080x1920 · music `drive` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | ChatGPT picks stores now. **Can it read yours?** / Shoppers ask AI before they buy. | ChatGPT picks stores now. You could lose yours. | अब ChatGPT स्टोर चुनता है। आपका स्टोर छूट सकता है। |
| 2 | +670% visits from AI assistants / To US retail sites, year on year. Source: Adobe. | Last Cyber Monday, visits from AI assistants to US stores went up six hundred and seventy percent. | पिछले Cyber Monday पर, AI असिस्टेंट से US स्टोर्स पर विज़िट 670 परसेंट बढ़ीं। |
| 3 | Product pages that **answer questions.** / Size, material, delivery, returns. | Write product pages that answer real questions. Size, delivery, returns. | प्रोडक्ट पेज ऐसे लिखो, जो असली सवालों का जवाब दें। साइज़, डिलीवरी, रिटर्न। |
| 4 | Structured data **on every product.** / Price, stock and reviews a machine can read. | Add structured data, so price, stock and reviews are readable. | स्ट्रक्चर्ड डेटा लगाओ, ताकि प्राइस, स्टॉक और रिव्यू पढ़े जा सकें। |
| 5 | Get **mentioned elsewhere.** / Reviews, guides and lists AI already trusts. | And get mentioned on the sites AI already trusts. Reviews, guides, lists. | और उन साइट्स पर नाम आए, जिन पर AI पहले से भरोसा करता है। |
| 6 | Comment **FOUND** / Free 20-minute call: how your store shows up on Google and in AI search. | Comment FOUND. At Softnear, we make stores easy to find, on Google and in AI answers. | कमेंट करो FOUND। Softnear में हम स्टोर को गूगल और AI, दोनों पर ढूंढने लायक बनाते हैं। |

## Files

- `reel.mp4`: music-only cut (render.py, 3.2 s per frame). **Not final**: every reel needs a voiceover.
- Voiceover not generated this run: Bloom balance was 0.21 credits on 2026-11-27, and the cloud run cannot download Bloom audio.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-11/week-11-30/reel-aisearch/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-11/week-11-30/reel-aisearch 2026-11/week-11-30/reel-aisearch/vo/hi 2026-11/week-11-30/reel-aisearch/reel-hi.mp4 --style drive
python3 _system/build_vo.py 2026-11/week-11-30/reel-aisearch 2026-11/week-11-30/reel-aisearch/vo/en 2026-11/week-11-30/reel-aisearch/reel-en.mp4 --style drive
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
