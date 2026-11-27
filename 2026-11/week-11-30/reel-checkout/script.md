# Reel reel-checkout (S9xI8)

Hook #23 The Statistic scored 62.6 OK · keyword `CHECKOUT` · 6 frames 1080x1920 · music `drive` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | 57% of Cyber Monday sales **were on a phone.** / Source: Adobe, 2025. | Fifty-seven percent of Cyber Monday sales were lost or won on phones. | Cyber Monday की 57 परसेंट सेल फ़ोन पर बनी या बिगड़ी। |
| 2 | 7 in 10 carts **never pay.** / Baymard: 70% cart abandonment. | Seven out of ten shoppers add to cart. And leave without paying. | दस में से सात शॉपर कार्ट में डालते हैं, और बिना पे किए चले जाते हैं। |
| 3 | Guest checkout. **No forced account.** / Let them pay first. | Let them check out as a guest. No forced account. | गेस्ट चेकआउट दो। ज़बरदस्ती अकाउंट मत बनवाओ। |
| 4 | Address **autocomplete.** / Less typing on a small screen. | Autocomplete the address. Less typing on a small screen. | एड्रेस ऑटोकम्प्लीट करो। छोटी स्क्रीन पर कम टाइपिंग। |
| 5 | Show the **full price early.** / Surprise costs kill sales. | Show delivery and the full price early. Surprise costs kill sales. | डिलीवरी और पूरा प्राइस पहले दिखाओ। सरप्राइज़ कॉस्ट सेल मार देती है। |
| 6 | Comment **CHECKOUT** / Free 20-minute call on your Shopify checkout. | Comment CHECKOUT. At Softnear, we design checkouts people finish on a phone. | कमेंट करो CHECKOUT। Softnear में हम ऐसे चेकआउट डिज़ाइन करते हैं, जो फ़ोन पर पूरे हों। |

## Files

- `reel.mp4`: music-only cut (render.py, 3.2 s per frame). **Not final**: every reel needs a voiceover.
- Voiceover not generated this run: Bloom balance was 0.21 credits on 2026-11-27, and the cloud run cannot download Bloom audio.

## Build the voiced versions (team, ~5 minutes)

```bash
# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.
#    Save as 2026-11/week-11-30/reel-checkout/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3
python3 _system/build_vo.py 2026-11/week-11-30/reel-checkout 2026-11/week-11-30/reel-checkout/vo/hi 2026-11/week-11-30/reel-checkout/reel-hi.mp4 --style drive
python3 _system/build_vo.py 2026-11/week-11-30/reel-checkout 2026-11/week-11-30/reel-checkout/vo/en 2026-11/week-11-30/reel-checkout/reel-en.mp4 --style drive
```

Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving.
