# Softnear content plan · week of 23 November 2026 (W48)

Built with `ig-plan` + `linkedin-content-planner`, written with `ig-carousel`, `ig-reel`, `ig-caption`, `linkedin-post-writer`. All 6 IG/FB captions pass `ig-human/detect.py` (PASS, 74.5-83.3); the 3 IG captions pass `caption.py` (READY). LinkedIn posts checked against the `linkedin-humanizer` audit rules (number-first or statement line 1, no question opener, 1,214-1,300 chars, no em dashes or reveal bridges, closing question, P.S., 2 hashtags, link in first comment). Reel hook 81.4 STRONG, beat sheet ~19 s, script detect.py 73.2 PASS. Times Asia/Kolkata. All 9 posts are in PostDesk as pending review.

**Results this week:** PostDesk insights say "keep the current plan" (15 scored posts across 6 days, 0 leads), so no proven/variation/experiment split this week.

## This week's targets (service x industry, none used in the last 4 weeks)

| pair | buyer | pain | keyword | lead offer | page |
|---|---|---|---|---|---|
| S13 Hire dedicated developers x I5 Software & tech | SaaS founders, CTOs and engineering leads; small software firms and digital agencies | one engineer short, sprint slips, long hiring loop | TRIAL | free 20-minute call (+ 7-day risk-free developer trial) | /hire |
| S8 AI automations x I1 BFSI | ops, customer-service and founder roles at NBFCs, lenders, insurers and insurance agencies | the same "where is my loan / has my policy renewed" question all day on WhatsApp | AGENT | free 20-minute call | /services/ai-development |
| S10 SEO services x I2 Education & e-learning | coaching institutes, tuition centres, schools, ed-tech admissions and marketing heads | parents search on Google and the institute doesn't show up | GOOGLE | free 20-minute call | /digital-marketing/white-label-seo (the S10 page in brand.md) |

From the content library: FB Tue, LI Wed and IG Fri apply the team's "net and water" idea to coaching institutes ("a beautiful, dry net"), as the library's follow-up ideas suggest (the net metaphor for another industry).

New coverage: first posts for I1 BFSI, I2 Education and I5 Software & tech; S13 tied to an industry for the first time.

## Calendar

| Day | Time | Platform | Format | Pair | Pillar | Formula / hook | Angle | Lead action | Goal |
|---|---|---|---|---|---|---|---|---|---|
| Mon 23 | 19:30 | Instagram | Carousel, 8 slides | S13xI5 | Buyer pain + fix (Teach) | #10 If This, Then Watch | One developer short? How to use a 7-day trial: real ticket day 1, PR by day 3, standup, decide on merged work | Comment TRIAL | Saves |
| Tue 24 | 13:30 | LinkedIn | Image | S8xI1 | How we build / AI in real software (Authority) | F7 number-first ledger (steps, no money figures) | 4 steps in every "where is my loan?" message; AI does 3 and drafts the 4th, a person approves money/KYC | Question + P.S. DM AGENT + link in first comment | Saves |
| Tue 24 | 18:30 | Facebook | Image | S10xI2 | Buyer pain + fix | repurposed | Coaching centres: search "tuition near me" tonight | Comment GOOGLE | Comments |
| Wed 25 | 13:30 | LinkedIn | Image | S10xI2 | Buyer pain + fix | F13 Bait-and-Switch Reversal | "No new website this year." Spend on the water first (Google profile, course pages), net & water | Question + P.S. DM GOOGLE + link in first comment | Likes |
| Wed 25 | 19:30 | Instagram | Reel, 6 frames, Hindi VO | S8xI1 | Buyer pain + fix (Opinion) | #22 Contrarian Flip (81.4) | Don't demo AI, put it where you repeat: the loan-status question | Comment AGENT | Reach |
| Thu 26 | 13:30 | LinkedIn | Image | S13xI5 | Offer | F5 Self-Proving Meta | 7 days is enough to judge a developer: the trial as a test the reader runs; agencies never explain who wrote the code | DM TRIAL + link in first comment | Comments |
| Thu 26 | 18:30 | Facebook | Image | S8xI1 | Offer | repurposed | "Sir, where is my loan?" AI drafts the reply, your team approves | Comment AGENT | Comments |
| Fri 27 | 19:30 | Instagram | Carousel, 8 slides | S10xI2 | Buyer pain + fix (Teach) | #14 The Callout | Parents Google you first: 4 coaching SEO checks + net & water | Comment GOOGLE | Saves |
| Sat 28 | 11:00 | Facebook | Image | S13xI5 | Offer (with proof) | repurposed | Small software firm or agency one developer short: 72 hours, 7-day trial, 500+ projects, 4.8 Clutch | Comment TRIAL | Comments |

Already in the week (carried over, not part of this plan): FB Mon 23 Shopify leaks Hindi reel (#37), IG Tue 24 Shopify leaks English reel (#40), LI Fri 27 Shopify leaks video (#39). Week totals: IG 4/5, FB 4/4, LI 4/4. R4: no pair on two platforms on the same day; S11xI8 (carried over) is not used by this plan.

Direct offers: 3 (LI Thu, FB Thu, FB Sat). Posts with no service: 0. Pillars: Buyer pain + fix 5, Offer 3, How we build/AI 1. IG mix: Teach / Opinion / Teach, never two in a row.

**Engagement (20 min/day):** 5 reach accounts (Indian SaaS and engineering-leadership voices, fintech/NBFC ops voices, education-marketing accounts), 3 peer dev agencies, 2 buyer accounts (mid-size NBFCs or insurance brokers, multi-city coaching institutes). Never pitch in a comment.

**Inbound-readiness check (LinkedIn):** receipt/data post: none (no new public numbers in brand.md) · soft offer ✓ (Thu) · no pillar over 60% ✓ · no formula repeated in 4 weeks ✓ (F7, F13, F5 new) · goal mix saves/likes/comments ✓, reposts missing this week. Missing again: a vulnerability/story post (needs a real team story).

## For the team to confirm before approving

- **Reel (IG Wed) has no voiceover yet.** Bloom generated all 6 English clips and 5 of 6 Hindi clips; Hindi clip 03 failed because Bloom ran out of credits, and the cloud run can't download Bloom files. PostDesk holds the silent cut. Top up Bloom, generate Hindi clip 03, then build `reel-hi.mp4` with `ig-wed-reel-agent/source/build_vo.py` (see `script.md`) and swap the media before approving.
- Process claims written by the planner: LI Tue / reel / FB Thu describe an AI agent that reads WhatsApp or email, matches the customer, pulls status from the loan or policy system and drafts the reply; a person approves anything about money, KYC or complaints; the agent never changes a record. Check this matches how we would build it and what lenders' compliance teams allow (WhatsApp Business API, data residency).
- LI Thu / IG Mon / FB Sat describe how a client can use the 7-day risk-free trial (real ticket day 1, PR by day 3, "walk away at the end of the week"), and that our developers work "under your name" for agencies. Confirm the trial terms are worded the way sales offers them.
- IG Fri / LI Wed / FB Tue describe what we set up for coaching SEO (Google Business Profile, a page per course and city, batches/timings/fee enquiry, WhatsApp button, Search Console). Adjust if our SEO process differs. The LinkedIn first-comment link goes to the S10 page in brand.md, which is the white-label SEO page; swap it for a better SEO page if one exists.
- Someone must reply to TRIAL, AGENT and GOOGLE comments/DMs.
- English-voiceover reel for LinkedIn is not scheduled (LI's extra slot this week is taken by #39). Add it to a later free slot if wanted: `calendar.py next posts.json linkedin video --key S8xI1 --lang english`.

Copy: `copy/` · Media: one folder per post · Reel script, voiceovers and rebuild: `ig-wed-reel-agent/script.md`, `reel-beats.txt`.
