# Reel reel-agent (S8xI3)

Hook #3 Nobody Tells You (spoken hook scored: "Nobody tells you this. Your AI agent needs an off switch." → 81.4 STRONG) · keyword `AGENT` · 6 frames 1080x1920 · music `uplift` (original, `_system/music.py`)

| frame | on screen (English) | English voiceover | Hindi voiceover |
| --- | --- | --- | --- |
| 1 | Your AI agent needs **an off switch.** / Nobody tells you. And a person who approves. | Nobody tells you this. Your AI agent needs an off switch. And a person who approves. | ये कोई नहीं बताता। आपके AI एजेंट को एक ऑफ़ स्विच चाहिए। और एक इंसान जो अप्रूव करे। |
| 2 | of companies using agents **hit an issue or near miss** / 1,754 senior leaders, last 12 months. | In a new EY survey, ninety-nine percent of companies using AI agents had an issue or a near miss this year. | EY के नए सर्वे में, AI एजेंट इस्तेमाल करने वाली निन्यानवे परसेंट कंपनियों में इस साल कोई गड़बड़ हुई, या होते-होते बची। |
| 3 | can **watch, stop and undo** their agents / Yet 41% let agents approve big decisions. | Only six percent can watch, stop and undo what their agents do. Yet forty-one percent let agents approve big decisions. | सिर्फ़ छह परसेंट कंपनियां अपने एजेंट को देख, रोक और सुधार सकती हैं। फिर भी इकतालीस परसेंट बड़े फ़ैसले एजेंट से अप्रूव करवाती हैं। |
| 4 | AI drafts. **A person approves.** / Refunds, limits, loan decisions: always a human. | Rule one: the agent drafts, a person approves. Refunds, limits and loan decisions always go to a human. | पहला नियम: एजेंट ड्राफ़्ट करे, इंसान अप्रूव करे। रिफ़ंड, लिमिट और लोन के फ़ैसले हमेशा इंसान के पास। |
| 5 | One switch **stops every agent.** / Every action logged. Every action reversible. | Rule two: one switch stops every agent, and every action is logged so you can undo it. | दूसरा नियम: एक स्विच से हर एजेंट रुक जाए, और हर काम का लॉग हो, ताकि उसे वापस किया जा सके। |
| 6 | Comment **AGENT** / Free 20-minute call on your AI agent's controls. | Comment AGENT. At Softnear, we build AI agents with the brakes built in. | कमेंट करो AGENT। Softnear में हम AI एजेंट बनाते हैं, ब्रेक के साथ। |

## Record it yourself (face to camera)

Each voiceover line is one short spoken sentence or two, so it can be read straight to a phone camera. Hook: say frame 1 in the first 2 seconds, looking into the lens, no intro. Then one line per cut. End on the keyword. Hindi and English versions both work; Instagram and Facebook use Hindi, LinkedIn English.

## Beat sheet (English VO, `beats.py`)

```
BEAT SHEET  ·  105 words  ·  ~38.2s at 165 wpm
========================================================================
  0:00.0   4.0s  HOOK    Nobody tells you this. Your AI agent needs an off switch.
                         ^ hook runs 4.0s, past the 3s mark
  0:04.0   1.8s          And a person who approves.
  0:05.8   7.6s          In a new EY survey, ninety-nine percent of companies using AI agents had an issue or a near miss this year.
                         ^ 7.6s on one beat
  0:13.4   4.4s          Only six percent can watch, stop and undo what their agents do.
                         ^ 4.4s on one beat
  0:17.8   2.9s  MID     Yet forty-one percent let agents approve big decisions.
  0:20.7   2.9s          Rule one: the agent drafts, a person approves.
  0:23.6   3.6s          Refunds, limits and loan decisions always go to a human.
  0:27.3   6.2s          Rule two: one switch stops every agent, and every action is logged so you can undo it.
                         ^ 6.2s on one beat
  0:33.5   0.7s          Comment AGENT.
  0:34.2   4.0s  CTA     At Softnear, we build AI agents with the brakes built in.
------------------------------------------------------------------------
  - Beat 1 takes 4.0s to say. Cut it to 8 words or fewer, or the hook lands after the decision has been made.
  - Beat(s) 3, 4, 8 run past 4s. Either split the line or change what is on screen inside it. A static frame is where people leave.
  - Beats 2-4 have nothing concrete in them. Put a number, a name or a price in one of them.
  - Loops: the last beat repeats "ai" from the hook. Second watches are free reach.
```

## Files

- `reel-hi.mp4` (Hindi VO + music: Instagram, Facebook) and `reel-en.mp4` (English VO + music: LinkedIn), built 18 Dec 2026 with `_system/tts.py` (Kokoro: Hindi hm_omega, English am_michael). `reel.mp4` is the music-only cut: never post it.
- To swap in a human voice: drop `01.mp3`..`06.mp3` into `vo/hi` or `vo/en` and run
  `python3 _system/build_vo.py 2026-12/week-12-21/reel-agent 2026-12/week-12-21/reel-agent/vo/hi 2026-12/week-12-21/reel-agent/reel-hi.mp4 --style uplift` (same for `en`).
