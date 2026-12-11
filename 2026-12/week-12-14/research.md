# Research · week of 14 December 2026 (W51)

Done on Fri 11 Dec 2026, 09:30-10:45 IST, before planning (PLAYBOOK step 1b). Facts marked **CHECK** go into copy only with the source in the PostDesk `media_brief` and "CHECK:" in the title. No competitor names in copy, no pricing.

## 1. Our own results (PostDesk `get_performance_insights`, 11 Dec)

Overall: 77 published, 34 scored, **0 leads recorded**. Decision **ready**: 6 proven, 2 variations, 1 experiment.
- **Do more:** service **S5 Website designing** (5 posts, 1.51x) and **reels** (12 posts, 1.35x).
- **Do less:** **Mon 19:30** slot (4 posts, 0.12x) and **carousels** (6 posts, 0.53x).
- Instagram alone: do more **I8 Retail** (1.61x), **reels** (1.53x), **Hindi** (1.51x); do less **English** (0.52x), Mon 19:30, carousels.

| account | readable? | top posts (index) | bottom posts | what they have in common |
|---|---|---|---|---|
| Instagram | yes (21 published, 16 scored) | Diwali reel with music 48.2x (78 views, 34 shares); **₹5,000 vs ₹25,000 website, English animated reel 4.09x (214 views, our best lead-post reach so far)**; Shopify "find the leaks" Hindi-VO reel 1.67x; ₹5,000 vs ₹25,000 Hindi reel 1.55x; Net & water Hindi reel 1.51x | 7-day trial carousel 0.09x (Mon 19:30); handover carousel 0.09x (Mon); wedding-venue reel 0.15x (Mon 19:30, music cut without voice); invoices carousel 0.51x; proof stat card 0.53x | **Top 4 lead posts are website/Shopify reels for shop owners (S5/S11 x I8) with a voice.** Bottom: carousels, everything posted Mon 19:30, and the one reel that went out without a voiceover. Still 0 keyword comments. |
| Facebook | **no** (21 published; views 0-5) | n/a (all 1x) | n/a | Token lacks `read_insights` + `pages_read_engagement` (15 posts) and `(#100) insights` field (4). Unmeasured. |
| LinkedIn company | **no** (23 published, 0 scored) | n/a | n/a | LinkedIn API 401: token needs `rw_organization_admin` + `r_organization_social`. |
| LinkedIn personal | **no** (3 published, 0 scored) | n/a | n/a | Posted manually, so PostDesk can't track them. Use "Publish now"/auto-post. |
| Threads | 3 scored (not ready) | RBI question 1.8x (2 replies); "website is the net" 1.0x (1 reply) | DPDP data-map opinion 0x (1 view) | **Questions tied to this week's news got replies; a compliance opinion with no question got nothing.** |

Rejected posts: **none** this week. Missed/failed: **13 posts** went past their time unpublished ("auto-post was off or PostDesk was not running"), among them 4 W50 reels. Two of them have been moved into the target week by the team: **#77** (FB reel, checkout, now Mon 14 Dec 14:36) and **#71** (IG carousel, DPDP, now Sun 20 Dec 19:30). Their status is still `failed`, so `calendar.py` ignores them, but they hold those two days if re-approved. This week leaves **FB Mon** and **IG Sun** free for them (33 new posts).

## 2. What buyers are talking about this week (14-20 Dec)

| # | moment | why it's timely | industry | source |
|---|---|---|---|---|
| T1 | **RBI draft directions on digital-fraud safeguards** (23 Nov 2026): emergency **stop switch** for outgoing debits, custom transaction and beneficiary limits, an overall daily limit, channel and time restrictions, digital channels **off by default** for new customers, a **trusted person** for some high-value transfers, wider "bank negligence". **Comments close 14 Dec 2026**; proposed effective 1 Jul 2027 (negligence parts 1 Jan 2027). Draft, not final. | Every bank, SFB, payments bank and co-op bank app team now has a design problem: where the switch and limits live in the app. Search: "rbi new rules digital payment", "rbi new rules for digital transactions", "rbi new guidelines for online payment". | I1 BFSI (I3 fintech) | [AIR / newsonair](https://newsonair.gov.in/rbi-proposes-additional-safeguards-for-electronic-banking-transactions-to-protect-customers-from-digital-fraud/), [Barristery summary](https://www.barristery.in/2026/11/rbi-digital-payment-rules-2026-proposed.html) (**CHECK**, draft) |
| T2 | **Shopify storefront script tags stop running on 1 March 2027** (no new or updated script tags since 1 Oct 2026; order-status page script tags already stopped 26 Aug 2026). Fix: theme app extensions, web pixels. An app developer's audit (20 Nov) found **53.4% of 1,495 stores** still fire leftover script code from inactive apps. Shopify Winter '27 Edition: **not announced** (Fall '26 shipped 28 Oct). | Shopify owners plan Q1 now; leftover app code is both a speed problem today and a breakage risk on 1 March. Search: "shopify script tag deprecation", "shopify script tags", "add script to shopify page". | I8 Retail & e-commerce | [shopify.dev](https://shopify.dev/docs/apps/build/online-store/script-tag-deprecation) (official), [Shopify Community audit](https://community.shopify.com/t/719625) (**CHECK**, vendor), [farabiulder](https://farabiulder.com/blog/shopify-editions-winter-2027) (no Winter '27) |
| T3 | **Delhi nursery admissions 2027-28**: DoE circular of 20 Nov 2026, open-seat forms in private schools **1-28 Dec 2026**, first list **20 Jan 2027** (EWS/DG seats separate, same window). | Parents are comparing preschools and schools online this fortnight; the school's website is the first visit. Search: "preschool website", "best preschool website design", "preschool website examples", "preschool academy near me". | I2 Education | [Edutribe (DoE circular)](https://www.edutribe.in/blog/delhi-nursery-admissions-2027-28-schedule-parent-guide), [Careers360](https://school.careers360.com/articles/delhi-ews-nursery-admission-2027-28) (**CHECK**) |
| T4 | **Year-end sale + Christmas/New Year footfall.** Myntra EORS 5-20 Dec; Flipkart Buy Buy from 5 Dec; Amazon Christmas sale and Flipkart year-end sale not yet announced (2025: 12-25 Dec and 24-29 Dec). | Shoppers check shop timings, offers and stock online before they walk in; local shops change hours over Christmas/New Year. Search: "website for shop", "how to make website for shop", "free website for shop", "best website for shop". | I8 Retail (local shops) | [Retales](https://retales.in/knowledge/articles/upcoming-sales-december-2026-india-christmas-year-end) (context only, no figures in copy) |
| T5 | **Christmas-New Year peak for hotels and homestays** (last week: rates ~40% above regular, Scapia). The same room sold on several booking sites at once is when inventory sync matters most. | Peak week = double-booking week if the channel manager, PMS and own booking engine aren't in sync. Search: "channel manager for hotels", "best channel manager for small hotels in india", "channel manager hotel api", "channel manager for hotel booking". | I6 Travel & hospitality | Keyword Tool (India); last week's [Kalkine/Scapia](https://www.kalkine.co.in/article/travel/indias-festive-travel-boom-drives-hotel-bookings-and-premium-stay-demand) (not repeated in copy) |
| T6 | **AI agents and coding agents, week to 6 Dec**: always-on personal agents with their own browser; coding agents that open a browser to test apps; an AI GitHub Action that reviews pull requests and can block merges. | Founder/CTO talk this week: when AI writes and reviews the code, who approves it? Fits brand position 3 (AI where a process repeats, people approve what commits the business). | personal LinkedIn | [Build Fast with AI recap](https://www.buildfastwithai.com/blogs/ai-weekly-recap-week-06-december-2026) (single blog recap: used as context only, no product names or numbers in copy) |

Considered and parked: ABDM/hospital deadlines (no single national date this week, [Nirmitee](https://nirmitee.io/blog/abdm-compliance-ab-pmjay-hospitals-2026-deadline/)); Shopify Winter '27 (not announced); GST RCM e-invoicing (covered with S7xI9 last week).

## 3. What they search (Keyword Tool, Google; guest access, metrics hidden)

| pair | phrases to use in captions / on screen | country |
|---|---|---|
| S11 Shopify x I8 | "shopify script tag deprecation", "shopify script tags", "add script to shopify page", "shopify javascript tag" | US |
| S5 Website x I8 shops | "website for shop", "how to make website for shop", "best website for shop", "free website for shop", "website for shop online" | India |
| S9 UI/UX x I1 BFSI | "rbi new rules digital payment", "rbi new rules for digital transactions", "rbi new guidelines for online payment", "latest rbi guidelines on digital transactions" | India |
| S5 Website x I2 preschools | "preschool website", "best preschool website design", "preschool website examples", "preschool website design", "preschool academy near me" | India |
| S7 API x I6 hotels | "channel manager for hotels", "best channel manager for small hotels in india", "channel manager hotel api", "channel manager for hotel booking" | India |

## 4. What is working on each platform now

- **Instagram:** our own data is the strongest signal: voiced reels about websites and Shopify for shop owners lead; carousels and Mon 19:30 trail. Platform notes (Dec 2026): "Your Algorithm" topic controls now reach the main feed; trial reels capped per 30 days; Meta testing a standalone DM app ([Metricool, 4 Dec](https://metricool.com/instagram-news/)). Sends/DMs and the first 3 seconds still decide reel reach (last week's sources).
- **LinkedIn:** across 116k+ creator posts, images +35%, personal story +33%, first-person first line +19%, video +15%, links in the body cost reach ([Flypost study](https://www.flypost.io/learn/linkedin-algorithm-study-data), carried from W50). The post-writer skill's 2026 notes: a specific number in line 1 +34%, question-first -34%, comment-gates are being suppressed since the March 2026 authenticity update.
- **Facebook:** unmeasured (tokens). Reels reuse the Instagram reels in Hindi on different days; images in plain language for owners.
- **Threads:** **communities launched 1 Dec 2026** (topic nominations, community cards, members-only replies, interest trends on the home feed) ([Android Central](https://www.androidcentral.com/apps-software/meta/threads-communities-new-ways-to-find-and-bring-people-together-roll-out)). One topic tag per post matters more now. Our replies came from timely questions.
- **Comparable accounts:** not reachable from the cloud run (no IG/LinkedIn browsing); formats from platform sources above.

## 5. Personal LinkedIn (founder conversations this week)

- **AI writes it, AI reviews it, who approves it?** Coding agents now test apps in a browser and an AI review step can block merges (T6). Position 3 applied to engineering: the person who approves owns the change.
- **Holiday change freeze:** the last week before Christmas is when risky deploys break production with half the team away. Opinion, no story needed.
- **Estimates in December:** 2027 budgets are being set; an honest estimate is a range with stated assumptions (positions 1 and 2). P.S. free cost and timeline estimate (service mention 1 of 2).
- **Working across time zones with US/UK/EU clients:** overlap hours and written handovers matter more than the time zone itself. P.S. 7-day developer trial (service mention 2 of 2).
- **Where not to use AI** (position 3, "an AI project where you said don't use AI here" is on the Stories wanted list: written as an opinion, no anecdote).
- **After launch:** the launch is the cheapest day in a product's life; plan for the year after.
- `founder-stories.md` still has **no entries**. Last week's NEEDS STORY post (#127) is unanswered; this week asks for a different one ("the first time a client from the USA/UK trusted an Indian team").

## What this changes this week

1. **R1 Five new pairs from this week's news:** S9xI1 RBI stop switch and limits (T1, keyword SWITCH) · S11xI8 Shopify script tags 1 March (T2, CLEANUP) · S5xI2 nursery admission website (T3, NURSERY) · S5xI8 shop website before Christmas/New Year (T4, WEBSITE) · S7xI6 channel sync against New Year double bookings (T5, ROOMS). None used in the last 4 weeks.
2. **R2 Lean into what works:** two S5 Website-designing pairs and two I8 Retail pairs (insights: S5 1.51x, I8 1.61x); all 4 reels for shop owners, parents' schools and bank apps carry a voice script and music.
3. **R3 Instagram:** 4 reels (Tue-Fri) + 2 single images, **no carousels**, **all Instagram captions in Hindi** (Hindi 1.51x vs English 0.52x). **Mon 19:30 gets a single image, not a reel**, so the slot that underperforms doesn't cost a reel.
4. **R4 Dates drive the days:** RBI comments close Mon 14 Dec (LinkedIn Mon); nursery forms close 28 Dec (reels early in the week); New Year double-booking before Christmas (Tue-Wed); shop holiday hours Thu-Sun.
5. **R5 Search phrases on screen and in captions:** "shopify script tags", "website for shop", "rbi new rules digital payment", "preschool website", "channel manager for hotels".
6. **R6 Experiment (one variable): Instagram Mon 19:30 with a single image** (format changed, slot kept) to separate a bad slot from bad formats; all 4 earlier Mon 19:30 posts were carousels or a voiceless reel.
7. **R7 LinkedIn company:** number- or statement-first lines, image on every post, one 3-image document (Shopify), one native video (English VO, Shopify reel), links only in the first comment, no comment-gates.
8. **R8 Personal LinkedIn:** opinions and lessons from T6 and Section 5; 2 P.S. service mentions; 1 NEEDS STORY; never the same idea as the company page this week.
9. **R9 Threads:** one question per post tied to the news, one topic tag (communities), 2 images, "DM us" twice at most.
10. **R10 Voice is the gap:** the one reel that shipped voiceless was a bottom-5 post. Bloom is still at 0.21 credits, so the team must build the voiceovers before approving (flagged in every reel title).
