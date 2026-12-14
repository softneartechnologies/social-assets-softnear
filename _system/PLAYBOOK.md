# Weekly content run

The scheduled task follows this file every week. It plans next week's posts for
Softnear's **five accounts** (LinkedIn company page, the co-founder's personal LinkedIn,
Instagram, Facebook page and Threads), **one post per account per day (up to 35 a week)**,
researches before it writes, renders the media (every reel with voiceover **and music**),
pushes the media here, and drafts every post into PostDesk for review.
Nothing is published by this job: PostDesk holds every post as "pending review".

**Owner update 2026-12-14 (overrides anything older): every reel ships WITH a voiceover.** Music-only
cuts got far less interaction, and the owner's own self-recorded reel (a script we wrote, his voice) beat
every reel we made. So: (1) after `render.py`, always run `python3 _system/tts.py <reel dir> --style <music>`
for every reel; it voices vo-hi.txt / vo-en.txt locally (Kokoro TTS, no credits needed) and builds
`reel-hi.mp4` + `reel-en.mp4` with music. Bloom/ElevenLabs is optional, never a blocker. (2) PostDesk reel
posts use `reel-hi.mp4` (Instagram, Facebook) or `reel-en.mp4` (LinkedIn), never the music-only `reel.mp4`.
(3) A reel without a voice is a failed render: fix it before create_posts, and never write "VO pending".
(4) Write every reel script so a person can record it on camera too (short spoken lines, a face-to-camera
hook), and in the final report offer the week's best script for the owner to record himself.

**Owner update 2026-11-26:** engagement was low
because posts were written from brand.md alone. From now on: (1) step 1b Research is
mandatory and every post must trace back to a research finding; (2) every reel/video has
background music (original, upbeat/motivational, ducked under the voice); (3) PostDesk
platforms `linkedin_personal` and `threads` get their own posts, written for that account,
never copied; (4) seven posts a week on each of the five accounts.

## 0. Setup (every run starts in a fresh workspace)

```bash
cd /home/claude
# Third-party skill packs are pinned to a reviewed commit. Update a hash only after reading what changed.
pin() { mkdir -p "$2" && git -C "$2" init -q && git -C "$2" remote add origin "$1" && GIT_LFS_SKIP_SMUDGE=1 git -C "$2" fetch -q --depth 1 origin "$3" && GIT_LFS_SKIP_SMUDGE=1 git -C "$2" checkout -q FETCH_HEAD; }
pin https://github.com/Jakeschincariol/instagram-agent-skill ig d03c56bb598be770c60b201f94237e5d1a4268a6
pin https://github.com/sergebulaev/linkedin-skills li 8f8bc4b40a2d5419b2dcf898772b85712cfbdf41
# the assets repo needs push access: call add_repo(owner=softneartechnologies, repo=social-assets-softnear, access=push) first
git clone --depth 1 https://github.com/softneartechnologies/social-assets-softnear assets
mkdir -p ~/.claude/instagram && cp assets/_system/brand.md ~/.claude/instagram/voice.md
cp assets/_system/brand.md li/references/voice-profile.md     # filled: yes
python3 -c "import playwright" && which ffmpeg                  # renderer needs both
pip install --break-system-packages -q kokoro-onnx soundfile   # voiceovers (_system/tts.py fetches the model from GitHub)
```

## 1. Target week and context

- Target week = the next Monday to Sunday after today (Asia/Kolkata).
- Week folder: `assets/YYYY-MM/week-MM-DD/` named after that Monday (month of the Monday).
- If that folder already exists, or PostDesk already has posts with campaign `Week of YYYY-MM-DD`, the week is done: only handle rejected posts (below), then stop and report.
- PostDesk `get_studio_info` and `list_posts(from=<Monday>, limit=200)`: note dates/platforms already taken (including reels carried over from earlier weeks). Run `python3 assets/_system/calendar.py check posts.json`. If a weekly-plan slot is already taken by a carried-over post, use `calendar.py next ... post` for that platform instead of double-booking. Follow "Calendar rules" below.
- PostDesk `get_performance_insights`: save `insights_markdown` to `assets/_system/insights.md`, then follow "Using results" below. If the tool is not available yet, skip this and plan as usual.
- PostDesk `list_posts status=rejected`: read `reviewer_notes`; fix and `update_post` those first, and apply the lesson to this week.
- Read `assets/_system/log.md`: do not repeat an angle or hook formula used in the last 4 weeks.
- Read `assets/_system/brand.md`: facts, pillars, positions, banned words. Never invent numbers or clients.
- Read `assets/_system/founder-stories.md` (the co-founder's real stories, opinions and lessons for the personal LinkedIn). Never invent an anecdote, client or number for the personal profile.
- Read `assets/_system/content-library.md`: the team's own scripts and point of view. Plan at least one post a week that develops an idea from it (new angle, follow-up, same metaphor for another industry), reuse its "Lines to keep", and don't rerun a script within 6 weeks. When the team gives a new script, add it there as a new entry (original text unchanged).

## 1b. Research (mandatory, before any planning; write it to `WEEK/research.md`)

Spend real effort here: this is the step that decides whether posts get engagement.
Use WebSearch (mode "extended" for news and trends), the Keyword Tool MCP
(`mcp__Keyword_Tool_Free_SEO_Keyword_Research__*`), and PostDesk results. Cite a source
URL or data point for every finding. Sections:

1. **Our own results.** `get_performance_insights` overall and once per platform
   (`platform=linkedin|linkedin_personal|instagram|facebook|threads`). List the top and
   bottom 5 posts per account with format, hook and topic, and say what they have in
   common. Known so far (2026-11-26): on Instagram every top post is a reel (1.16x to 1.38x,
   Diwali reel with music 39.8x and 34 shares) and every bottom post is a carousel
   (0.08x to 0.84x). If results are not readable (token errors), say so in the report.
2. **What buyers are talking about this week**, per target industry (BFSI, education,
   fintech, logistics, healthcare, retail, travel, manufacturing, software): news,
   regulation, deadlines, seasonal moments in India, the USA and the UK (e.g. an RBI
   circular, admission season, a festival sale, a new AI model or tool). Pick 3-5 hooks
   that are timely *this* week.
3. **What they search.** Keyword Tool suggestions (Google, India and the US; Instagram
   and YouTube where available) for each target service x industry, e.g. "lms
   development", "loan app development cost", "shopify speed". Use the exact phrases in
   captions, hashtags and on-screen text.
4. **What is working on each platform now.** Search for this month's high-engagement
   formats and hooks for B2B software/agency content on LinkedIn (company vs personal),
   Instagram Reels, Facebook and Threads. Look at 3-5 comparable Indian and global dev
   agencies/SaaS founders and note the formats and topics that get comments.
5. **Personal LinkedIn.** Founder/CTO conversations this week (AI agents, hiring,
   outsourcing, pricing, remote teams, building in India for global clients) where the
   co-founder has a real opinion from `brand.md` positions or `founder-stories.md`.

End `research.md` with "What this changes this week": 5-10 bullet decisions (topics,
hooks, formats). `plan.md` must reference a research bullet for every post. Facts found in
research may go into copy only from reputable sources, cited in the PostDesk
`media_brief`, and marked "CHECK:" in the title. Never use a competitor's name in copy.

## 2. Plan (use the skills' own rules)

Read and follow:
- `ig/skills/ig-plan/SKILL.md` for the Instagram week (Proof / Teach / Opinion / Story / Offer mix, hook formula numbers from `ig/skills/ig-reel/hooks.json`).
- `li/skills/linkedin-content-planner/SKILL.md` for the LinkedIn week (pillar mix, F-formula per day, goal mix, inbound-readiness check).

Weekly slots (studio timezone Asia/Kolkata):

| account (PostDesk platform) | posts / week | time (IST), every day | formats (default mix, adjust from research) |
| --- | --- | --- | --- |
| LinkedIn company (`linkedin`) | 7 | 13:30 Mon-Fri, 10:30 Sat-Sun | 4 image posts (1200x1200), 1 multi-image/carousel, 1 video (English VO reel + music), 1 proof/people post |
| LinkedIn personal (`linkedin_personal`) | 7 | 18:30 | founder posts in first person: mostly text (900-1,500 chars), 2-3 with an image; see "Personal LinkedIn" below |
| Instagram (`instagram`) | 7 | 19:30 | 4 reels (1080x1920, Hindi VO + music), 2 carousels (6-8 slides, 1080x1350), 1 single image or quote card |
| Facebook (`facebook`) | 7 | 18:30 Mon-Fri, 11:00 Sat-Sun | 3 reels (reuse the week's IG reels on a different day, Hindi VO), 4 images (1200x1200) |
| Threads (`threads`) | 7 | 12:30 | text-first, 500 characters max (emojis count extra), English, one question or opinion each; 2-3 with an image |

Fewer than 7 on an account only when an earlier extra post already holds that day (R1).
One reel can serve IG, FB and LinkedIn on different days (R4) with the right voice
language per platform (R5), so 4 reels cover the week's 8+ reel/video slots.

### Personal LinkedIn (co-founder profile)

- Voice: the co-founder, first person ("I"), founder stories + opinions. Running Softnear
  since 2018, building for clients in India, the USA, the UK and Europe, hiring, scoping,
  mistakes, AI in real projects. Not an ad: at most 2 of 7 posts mention a Softnear service,
  and only in the P.S.
- Material comes from `_system/founder-stories.md` and the positions in `brand.md`.
  If a post needs a story the file doesn't have, write the post around an opinion or a
  lesson instead, or leave `{{story: ...}}` with a question for the co-founder and put
  "NEEDS STORY" in the PostDesk title. Never invent a client, a number or an event.
- Use `li/skills/linkedin-post-writer` founders edition (angles A1-A10) and the
  `linkedin-humanizer` audit. Number-first or statement line 1, closing question,
  0-2 hashtags, no links in the body (first comment).
- Never post the same idea on the company page and the personal profile in the same week;
  the personal post may comment on a company post from an earlier week.

### Threads

- English, plain and conversational, ≤500 characters. One thought per post: a sharp
  opinion, a tip, a question to founders, or a behind-the-scenes line. Lead keyword or
  "DM us" at most twice a week; the rest build conversation. 0-1 hashtag (Threads uses one
  topic tag). Run `humanize.py` + `detect.py` until PASS.

### Using results (`_system/insights.md`, rewritten every run)

- If the file says **keep the current plan**, do exactly that. Early numbers are too noisy to act on.
- Otherwise split the 9 weekly-plan posts as the file says, normally 6 proven, 2 variations of what works and 1 experiment. Tell each one apart in `plan.md`.
- Give more of the week's target pairs, hooks and formats to the "Do more of this" list, and drop or rework the "Do less of this" list.
- Results only choose among allowed options. They never override the calendar rules, the slots, `brand.md`, the lead offers or team approval, and their numbers never go in post copy.
- Change one thing at a time in the experiment post, so its result means something.
- List any "Tracking problems" from the file in the final report.

### Calendar rules (set by the owner on 2026-11-08, never break them)

The calendar must never overlap. `python3 _system/calendar.py` enforces these rules:

- **R1 One post per platform per day.** Never two Instagram (or two Facebook, two LinkedIn) posts on the same date.
- **R2 Weekly caps (Mon-Sun):** 7 per account (one a day) on Instagram, Facebook, LinkedIn company, LinkedIn personal and Threads (owner update 2026-11-26).
- **R3 Slots.** Every account has one fixed daily time (table above). Extra reels/videos (anything made outside the weekly run: Hindi/English reels, festival videos, ad-hoc requests) take that account's slot on the next free day (`calendar.py next`); the weekly run then fills only the days still free.
- **R4 Same idea, different days.** The same service x industry piece never runs on two platforms on the same day; spread it across the week.
- **R5 One language per platform.** LinkedIn (company and personal) and Threads get the English version. Facebook and Instagram get the Hindi version when one exists. Hindi and English versions of the same piece never go to the same platform in the same week; a second-language copy, if the team wants it at all, goes into a later week's free extra slot.
- **New reel or video?** Never squeeze it into a taken day and never move a planned post for it. Save `list_posts(from=today, limit=200)` as JSON and run
  `python3 _system/calendar.py next posts.json instagram reel --after YYYY-MM-DD --lang hindi --key S5xI8`
  (same for `facebook reel` / `linkedin video`). Use the date it prints; if the week's extra slots are full it rolls to the next week.
- **Before and after every create_posts / update_post batch**, save `list_posts` again and run `python3 _system/calendar.py check posts.json`. It must print `OK`. If it does not, reschedule pending posts (never published ones) until it does, and report what moved.
- Posts moved to a later week keep their original `campaign`, so the "week already planned" check below is not fooled by them; the weekly run plans around them using the free planned slots.

Rules for the mix (lead generation first, see "Lead generation rules" in `brand.md`):
- **Five accounts, daily (2026-11-26):** pick **5** service x industry pairs a week (research decides which). Rotate them so each account covers every pair at least once and no pair is on two accounts the same day (R4), e.g. day d, account k -> pair (d + k) mod 5. Per account per week: at least 2 direct offers (company accounts) and at most 2 posts with no service. Personal LinkedIn and Threads follow their own sections above; the pairs are a guide for them, not a rule.
- **Pick this week's targets first (original rule, now 5 pairs).** Choose 3 service x industry pairs from the tables in `brand.md` (e.g. S11 Shopify x I8 Retail, S8 AI automations x I4 Logistics, S2 App development x I7 Healthcare). Read `_system/log.md` and pick pairs not used in the last 4 weeks, so every service and industry gets covered over time.
- Each pair gets one post per platform, rewritten for that platform's buyer:
  - LinkedIn: decision makers (founders, CTOs, ops and marketing heads) in that industry.
  - Instagram: founders and small-business owners; carousels for checklists and cost breakdowns, the reel for the sharpest pain point.
  - Facebook: small and mid-size business owners; plain language, local-business examples.
- Every post: buyer named in the first 2 lines, one pain, one service as the fix, one lead action with a keyword or link, and a lead offer from `brand.md`. Use the title format in step 6.
- At least 2 posts a week are direct offers; at most 1 post a week has no service in it (proof or people).
- Use the industry's own words and search terms in captions (e.g. "LMS", "patient app", "dispatch app", "Shopify theme") so Instagram and LinkedIn search can find them. Hashtags: industry + service, specific, never generic.
- If the `social-media-skills` plugin is available, use `facebook-strategy` for the Facebook week and `experimentation-and-ab-testing` to design the experiment post. Use `threads-post` only when the team asks for Threads posts.
- Facebook posts can share an idea with LinkedIn/Instagram but are rewritten for small-business owners (`li/skills/linkedin-repurposer/SKILL.md`, `ig/skills/ig-repurpose/SKILL.md`). Never copy-paste between platforms.
- Links: service page + UTM tags (`brand.md`, rule 5).

Write the plan to `WEEK/plan.md` (the calendar table from the skills, plus target pair, buyer, angle, pillar, formula, lead action/keyword and lead offer per post).

## 3. Write the copy

- Instagram carousels: `ig/skills/ig-carousel/SKILL.md` (cover <= 6 words, one idea per slide, recap slide, one CTA). Caption = Job B in `ig/skills/ig-caption/SKILL.md`.
- Reels follow "Reels and video" in `brand.md`: English on-screen text, a voiceover always, **music always**, and two versions (Hindi voiceover and English voiceover). Build voiced versions with `python3 _system/build_vo.py <frames dir> <vo dir> <out.mp4> --style uplift|drive|warm` (voice + ducked music + a whoosh on every card). `render.py` already puts music under every `reel.mp4` it makes; set `"music": "drive"` or `"warm"` on a reel post in `week.json` to change the feel. If the team drops licensed tracks into `_system/assets/music/*.mp3`, those are used instead of the generated bed. Never ship a silent file. Example build: `2026-11/week-11-09/ig-reel-jaal-paani/` (`script.md` + `source/`).
- Instagram reel: `ig/skills/ig-reel/SKILL.md`. Score 3 hooks with `python3 ig/skills/ig-reel/hookscore.py`, keep the best. Caption = Job A. Put the voiceover script and beat sheet (`beats.py`) in the PostDesk `media_brief` so the team can re-shoot it with a face if they want.
- Every Instagram caption: run `python3 ig/skills/ig-human/humanize.py`, then `detect.py` until PASS, then `python3 ig/skills/ig-caption/caption.py FILE --keywords "..."` until READY. No links in IG captions.
- LinkedIn: `li/skills/linkedin-post-writer/SKILL.md` (number-first or statement line 1, never a question first, 900-1,300 chars, closing question, 0-2 hashtags, link in first comment). Then apply `li/skills/linkedin-humanizer/SKILL.md` in audit mode and fix blockers.
- Facebook: conversational, 300-700 chars, one question, link to the relevant softnear.com page in `link_url`. Run it through `humanize.py` + `detect.py` too.

## 4. Render the media

Write `WEEK/week.json`:

```json
{
  "handle": "@official_softnear",
  "posts": [
    {"id": "li-tue-scope", "platform": "linkedin", "format": "image",
     "slides": [{"kind": "headline", "eyebrow": "How we build",
                 "title": "Most projects fail on ~~bad code.~~ unclear scope",
                 "sub": "Nobody agreed on what ==done== looks like.",
                 "chips": ["Scope", "Users", "?Definition of done"]}]},
    {"id": "ig-mon-mvp", "platform": "instagram", "format": "carousel", "slides": [...]},
    {"id": "ig-fri-reel", "platform": "instagram", "format": "reel", "seconds_per_slide": 2.8, "slides": [...]}
  ]
}
```

Slide kinds: `headline` (eyebrow, title, sub, chips), `list` (eyebrow, title, items[{text, tag}], highlight index), `point` (eyebrow, title, body), `stat` (eyebrow, big, title, body), `statement` (eyebrow, title, sub; vertically centred), `cta` (title, body, button).
Markup: `==highlight==`, `~~strike~~`, `**blue**`. A chip starting with `?` is the highlighted one.

```bash
cd assets && python3 _system/render.py YYYY-MM/week-MM-DD/week.json
# then voice every reel (mandatory, owner 2026-12-14): writes vo/hi, vo/en, reel-hi.mp4, reel-en.mp4
for r in YYYY-MM/week-MM-DD/reel-*/; do python3 _system/tts.py "$r" --style <music of that reel>; done
```

Check each reel-hi.mp4 / reel-en.mp4 has an audio stream and runs longer than the music cut (cards follow the voice).

Then open every PNG with the Read tool and check: no text overflowing the footer, nothing clipped, headline readable at thumbnail size, slide counter correct. Shorten copy and re-render until clean.

## 5. Push the media

```bash
cd assets && git add -A && git commit -m "Week of YYYY-MM-DD: plan and media" && git fetch origin main && git rebase origin/main && git push origin HEAD:main
```

Public URL of a file: `https://raw.githubusercontent.com/softneartechnologies/social-assets-softnear/main/<path>`. Check one with `curl -sI` before using them.

## 6. Draft into PostDesk

Use the `postdesk-softnear` connector (tools `mcp__postdesk-softnear__*`).

`create_posts` with all of the week's posts (up to 35; batches of up to 50):
- `campaign`: `Week of YYYY-MM-DD`
- `title`: `W<ISO week> – S<service>xI<industry> – <pillar> – <angle> – keyword <KEYWORD> – <Hindi or English>`, e.g. `W46 – S11xI8 – Offer – Shopify speed – keyword SPEED – English`. This is the only title format; `calendar.py` reads the pair and language from it.
- `service`, `industry`, `pillar`, `hook`, `lead_keyword`, `language`: set all six on every post, because results are grouped by them
- `content` without hashtags; `hashtags` separate; `first_comment` for the LinkedIn link
- `media_urls`: raw URLs in slide order (reel: the MP4 first)
- `post_type`: post / carousel / reel
- `media_brief`: slide copy, alt text, and for the reel the script and beat sheet

Then save `list_posts(from=<Monday>, limit=200)` and run `python3 _system/calendar.py check posts.json`; it must print `OK` before the run ends.

## 7. Log and report

Commit `_system/insights.md` with the log. Append to `_system/log.md`: week, each post's platform, service x industry pair, pillar, formula/hook number, angle, keyword. Before planning, also read PostDesk comments/notes and any lead feedback the team leaves in `_system/leads.md`, and plan more of what produced leads. The team records DMs and calls on each published post in PostDesk, which feeds the results above; `leads.md` remains for notes that don't belong to one post. Commit and push.
Finish with a short message: what was planned, the folder link, and anything flagged (rejected posts fixed, `{{number}}` placeholders, render problems).
