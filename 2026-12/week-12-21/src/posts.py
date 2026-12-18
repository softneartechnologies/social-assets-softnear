"""Copy for the week of 2026-12-21 (W52). Builds postdesk.json and copy/*.txt for the linters."""
import json
from pathlib import Path

W = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/softneartechnologies/social-assets-softnear/main/2026-12/week-12-21/"
CAMPAIGN = "Week of 2026-12-21"
PAGES = {"S1": "/services/web-development", "S2": "/services/mobile-app-development", "S5": "/services",
         "S6": "/services", "S8": "/services/ai-development", "S12": "/services/ai-development", "S13": "/hire"}
TIME = {"linkedin": "13:30", "linkedin_personal": "18:30", "instagram": "19:30", "facebook": "18:30", "threads": "12:30"}
WEEKEND = {"linkedin": "10:30", "facebook": "11:00"}
DATES = {"Mon": "2026-12-21", "Tue": "2026-12-22", "Wed": "2026-12-23", "Thu": "2026-12-24",
         "Fri": "2026-12-25", "Sat": "2026-12-26", "Sun": "2026-12-27"}

SRC = {
 "A": "Shopify BFCM 2026 release, 1 Dec 2026 (approximate, unaudited): orders from AI channels 6.6x, AI-driven traffic 5.8x vs 2025, via https://weverve.com/shopify-bfcm-2026-results-ecommerce/ . Recomaze study reported by EMARKETER, 8 Jun 2026: 9,720 stores, 58,320 AI recommendation tests, 60% of stores won none of six queries; winners had readable, trusted product data. https://www.emarketer.com/content/gemini-ignores-most-stores-rewards-readable-product-data (vendor study).",
 "C": "EY / Oxford Economics survey of 1,754 senior leaders (orgs with $250M+ revenue), reported by Fortune 11 Dec 2026: 99% of organisations using AI agents had at least one issue or near miss in 12 months needing intervention (includes errors caught early, severity not measured); 41% let agents make or approve material business decisions; 6% have an 'agentic chain of control' (monitor, detect runaway behaviour, recover). https://fortune.com/2026/12/11/ai-agents-ey-survey-near-misses-controls/",
 "D": "Restaurant Times, 2 Jan 2026: on 31 Dec 2025 Zomato and Blinkit (Eternal) delivered an all-time high of 75 lakh orders, per Deepinder Goyal; unions had called strikes on Christmas Day and NYE. https://www.restauranttimes.com/news/politics/delivery-platforms-india-record-orders/ (copy says 'two of India's biggest delivery apps', no names).",
 "E": "Notification 04/2026-Central Tax, 26 Oct 2026 (amends 13/2020-CT): from 1 Jan 2027, self-invoices for reverse-charge supplies from unregistered persons and for import of services need an IRN; applies to taxpayers already on e-invoicing (AATO above Rs 5 crore); invoice without required IRN not treated as an invoice (Rule 48(5)), ITC at risk. https://itrngst.com/guides/gst/rcm-e-invoicing-notification-04-2026-january-2027-guide/ , https://www.skmassociates.com/post/gst-e-invoicing-reverse-charge-import-services-2027 . Verify against the CBIC gazette text.",
 "B": "Context only, no figures in copy: New Year health-package offers already running (Metropolis New Year packages page; Qris Health New Year app offer, Delhi NCR). Script develops the team's 'jaal aur paani' (net and water) script from content-library.md.",
}

P = []
def add(**k): P.append(k)

# ---------------- LinkedIn company ----------------
add(id="li-mon-driver", platform="linkedin", day="Mon", pair="S2xI4", pillar="Buyer pain + fix", hook="F19 Anecdote-Meets-Evidence Bridge",
    kw="DRIVER", lang="english", angle="New Year's Eve: 75 lakh orders, the night your driver app gets tested", check="75 lakh NYE 2025 orders (company-reported)",
    media=["li-mon-driver/slide-01.png"], research="T3, R1, R7", role="proven",
    content="""75 lakh orders in one night. That was last New Year's Eve, on just two of India's biggest delivery apps.

Delivery-worker unions had called strikes for Christmas Day and New Year's Eve too. The orders still went out.

If you run a delivery, courier, pharmacy or grocery business, your 31 December will be smaller. But your driver app gets the same test.

What usually breaks first, in the apps we're asked to fix:

→ No signal in a basement or a lift lobby, so the order can't be closed and the driver calls the office
→ Proof of delivery needs four screens, so drivers skip it and disputes start on 1 January
→ Earnings show up a day late, so drivers can't tell whether another trip is worth it

Each of these has a plain fix. The app works offline and syncs later. Proof is one tap: photo, OTP or signature. Today's earnings sit on the home screen.

None of this is new technology. It's a list to test before the busiest night.

Ops heads in delivery and logistics: which of these three would break first in your app?

P.S. DM us DRIVER for a free cost and timeline estimate on your driver app. Link in the first comment.""",
    hashtags=["#logistics", "#appdevelopment"])

add(id="li-tue-rcm", platform="linkedin", day="Tue", pair="S12xI9", pillar="Buyer pain + fix", hook="F3 Year-over-Year Pivot",
    kw="RCM", lang="english", angle="RCM self-invoices need an IRN from 1 Jan: read, flag, approve", check="Notification 04/2026-CT, IRN for RCM self-invoices from 1 Jan 2027",
    media=["li-tue-rcm/slide-01.png", "li-tue-rcm/slide-02.png", "li-tue-rcm/slide-03.png"], post_type="carousel", research="T4, R1, R7", role="variation (3-image document)",
    content="""In 2026, an RCM self-invoice was a file your accountant made at month-end. From 1 January 2027, it needs an IRN.

Notification 04/2026-Central Tax brings two kinds of self-invoice into e-invoicing: reverse-charge purchases from unregistered suppliers, and import of services. It applies if your firm is already on e-invoicing (aggregate turnover above ₹5 crore). Without the IRN, the document may not count as an invoice, and the input tax credit is at risk.

In a factory, these bills rarely arrive cleanly. A transporter's slip. A labour contractor's handwritten bill. A photo on WhatsApp that someone types in on the 28th.

Those bills, more than the portal, are what will hurt in January.

What we'd set up in the next ten working days:

→ Document AI reads every incoming bill, paper or photo
→ It flags the ones that fall under reverse charge and drafts the self-invoice
→ Your accountant approves, and only then does the system request the IRN

The AI does the reading, which repeats a hundred times a month. A person makes the tax call.

Finance and plant heads: who in your team will catch the first RCM bill on 1 January?

P.S. DM us RCM for a free 20-minute call. Link in the first comment.""",
    hashtags=["#GST", "#manufacturing"])

add(id="li-wed-agent", platform="linkedin", day="Wed", pair="S8xI3", pillar="Buyer pain + fix", hook="F9 Curiosity-Gap Teaser",
    kw="AGENT", lang="english", angle="41% let agents approve big decisions, 6% can stop them", check="EY survey 99%/41%/6%, Fortune 11 Dec",
    media=["li-wed-agent/slide-01.png"], research="T2, R1, R7", role="proven",
    content="""41% of companies using AI agents let them make or approve material business decisions. Only 6% can watch, stop and undo what those agents do.

That's from an EY survey of 1,754 senior leaders, reported last week. 99% of the companies using agents had at least one issue or near miss in the past year. Most were caught early. The survey didn't measure how bad they were.

The 6% have one thing the others don't. EY calls it a chain of control: they can monitor every agent, spot one going off course, and reverse what it did.

In fintech and lending, the actions that need this are easy to name. A refund. A limit increase. A loan decision. A message to a borrower about money.

How we build agents for these teams:

→ The agent drafts. A person approves anything that moves money or makes a promise.
→ One switch stops every agent at once, and the switch is tested, not just documented.
→ Every action is logged with enough detail to undo it.

With these in place, teams usually end up giving the agent more work, because they trust it.

Fintech and ops leaders: if your agent made a wrong call at 2 am tonight, who would know first?

P.S. DM us AGENT for a free 20-minute call. Link in the first comment.""",
    hashtags=["#fintech", "#AIagents"])

add(id="li-thu-clinic", platform="linkedin", day="Thu", pair="S5xI7", pillar="Opinion", hook="F8 Paid-vs-Free Reversal",
    kw="CLINIC", lang="english", angle="a clinic website is a net, patients are in the water", check=None,
    media=["li-thu-clinic/slide-01.png"], research="T5, R1, R3", role="proven (S5 do more)",
    content="""We build clinic websites. And we tell every clinic owner the same thing first: a website on its own won't bring you patients.

A website is a net. A net catches nothing until it's in the water.

The water is in three places:
→ ads, which cost money
→ Google, which takes time
→ social media, which takes effort

A clinic that built a site and stopped there has a good-looking net, sitting dry.

January is when this shows. People book the health check-up they promised themselves. They search on a phone, compare three clinics, and call the one that answers their question fastest.

The checklist we'd normally walk a client through, free:

1. Timings for this week on the home page, matching your Google profile
2. Each doctor's name, speciality and the days they sit
3. A Book or WhatsApp button that works on a phone without zooming
4. One source of traffic you'll actually keep running: ads, Google or social

If any one of the four is missing, the other three work at half strength.

Clinic owners and practice managers: which of the four does your clinic have today?

P.S. DM us CLINIC for a free 20-minute call on your clinic's website. Link in the first comment.""",
    hashtags=["#healthcare", "#webdesign"])

add(id="li-fri-store", platform="linkedin", day="Fri", pair="S6xI8", pillar="Offer", hook="F5 Self-Proving Meta (test it yourself)",
    kw="PRODUCT", lang="english", angle="60% of stores never recommended by AI; product pages AI can read", check="Recomaze 60% of 9,720 stores; Shopify AI orders 6.6x",
    media=["li-fri-store/slide-01.png"], research="T1, R1, R5", role="proven (I8)",
    content="""60% of online stores were never recommended by an AI shopping assistant. Not once, across 58,320 test queries.

That's from a study of 9,720 stores by Recomaze, a product-discovery company. The stores that did get picked weren't the biggest. They were the ones whose product pages an AI could read and trust.

Shopify said orders from AI channels grew 6.6 times over this year's Black Friday weekend.

Try this on your own store today. Ask an AI assistant for the thing you sell, the way a customer would: "warm boots for city winters under 5,000". See whether you come up, and what it says about you.

If you don't, the fix is usually on the product page, not in an ad:

→ a title that says what it is and who it's for
→ size, material, fit and stock filled in as attributes, not buried in a paragraph
→ one honest line on where it doesn't fit
→ a description on every photo

We build and rework e-commerce stores with this in mind. If you'd like a second pair of eyes on your top 10 product pages, we'll do a free 20-minute call on them.

Store owners and e-commerce heads: did your store show up when you asked?

DM us PRODUCT, or use the link in the first comment.""",
    hashtags=["#ecommerce", "#AIsearch"])

add(id="li-sat-proof", platform="linkedin", day="Sat", pair=None, pillar="Proof and people", hook="F16 Status-Strip Humility",
    kw=None, lang="english", angle="the everyday stack behind 500+ app projects", check=None,
    media=["li-sat-proof/slide-01.png"], research="R7 (proof post), Section 1 (LinkedIn unmeasured: keep plan)", role="proven",
    content="""500+ mobile app projects in, people still ask us which stack is best.

The honest answer is boring. We use the same few tools almost every day:

→ React, Next.js and Node.js for web products
→ Python, with Django or FastAPI, for back ends and anything with data or AI
→ Flutter and React Native for mobile, depending on what the app needs from the phone
→ AWS, Docker and MongoDB to run it all

We picked them because most good developers already know them. When a client's own team takes over the code, or a new developer joins in 72 hours, nobody has to learn something exotic first. That's half the reason. A developer who joins one of our projects halfway through usually recognises the code by the end of the first day.

A stack is a hiring decision as much as a technical one.

It's also why we sign an NDA before any code is shared, and why we keep our clients' work out of these posts.

Founders and CTOs: what's the one tool in your stack you'd never give up?""",
    hashtags=["#softwaredevelopment"])

add(id="li-sun-video", platform="linkedin", day="Sun", pair="S8xI3", pillar="Offer", hook="#3 Nobody Tells You (video)",
    kw="AGENT", lang="english", angle="video: your AI agent needs an off switch", check="EY survey 99%/41%/6%",
    media=["reel-agent/reel-en.mp4", "reel-agent/slide-01.png"], post_type="reel", research="T2, R2, R7", role="variation (native video, English VO)",
    content="""Your AI agent needs an off switch. And a person who approves.

In EY's new survey, 99% of companies using AI agents had an issue or a near miss this year. Only 6% can watch, stop and undo what their agents do.

Two rules we build into every agent for fintech and lending teams, in under a minute.

If you're putting an agent near refunds, limits or loan decisions in 2027, we'll do a free 20-minute call on its controls. DM us AGENT, or use the link in the first comment.""",
    hashtags=["#AIagents", "#fintech"])

# ---------------- LinkedIn personal ----------------
add(id="lp-mon-reply", platform="linkedin_personal", day="Mon", pair=None, pillar="Founder opinion", hook="F13 Bait-and-Switch Reversal",
    kw=None, lang="english", angle="one business day, every enquiry, even Christmas week", check=None,
    media=["lp-mon-reply/slide-01.png"], research="Section 5 (year-end inboxes)", role="founder",
    content="""We reply to every enquiry within one business day. Including the ones that arrive this week.

I know how that sounds in Christmas week. Half the industry has an out-of-office on until 5 January, and that's fair. People need the break.

Something I've noticed since we started Softnear in 2018: The week between Christmas and New Year is when a lot of founders finally sit down and write the email they've been putting off since October. The app idea. The site that needs replacing. The team that needs two more developers in January.

They send it. And then they wait two weeks for a reply.

By then, the energy's gone. Or someone else answered first.

So our rule doesn't take a holiday, even if most of us do. Someone reads every message within a business day and replies with something useful: a question, a next step, or an honest "this isn't for us".

It's not a big operational trick. It's a rota and a shared inbox.

I'd rather reply on 29 December than send the nicest auto-reply.

Founders: what's the longest you've waited for a vendor to reply, and did you still hire them?""",
    hashtags=[])

add(id="lp-tue-aicost", platform="linkedin_personal", day="Tue", pair=None, pillar="Founder opinion", hook="F17 Controlled A/B Anecdote (thought experiment)",
    kw=None, lang="english", angle="budget AI per workflow, not per call", check=None,
    media=[], research="Section 5 (AI cost per workflow)", role="founder",
    content="""Budget AI per workflow, not per API call. It's the most useful number I've changed my mind about this year.

Picture two teams building the same AI feature: draft a reply to a customer email.

Team A prices it per call. One request, a few paise, done. The budget looks tiny.

Team B prices the whole job. Read the email. Look up the order. Check the policy. Draft. Re-check against the policy. Hand it to a person. Log it. That's six or seven calls, sometimes a retry or two.

Same feature. Team B's estimate is several times higher, and it's the one that's right.

Agents now chain calls on their own, in loops, and loops are where the bill lives.

What we do on client projects:

→ price one complete task end to end, with retries, before writing the feature
→ set a ceiling per task, not per month
→ show the cost per task on the same dashboard as the success rate

Then the conversation with the CFO is simple: this is what one handled email costs, and this is what a person's time on it costs.

Engineering leads: do you know what one finished task costs in your AI feature, or only the monthly bill?""",
    hashtags=["#AI"])

add(id="lp-wed-agency", platform="linkedin_personal", day="Wed", pair=None, pillar="Founder opinion", hook="F20 Diverging-Curves Close",
    kw=None, lang="english", angle="agencies should never have to explain who wrote the code", check=None,
    media=[], research="Section 5 (agencies, position 5)", role="founder",
    content="""An agency should never have to explain to its client who actually wrote the code.

That's been one of our rules for white-label work since the start, and January is when it gets tested. Agencies close the year with signed projects and too few developers, and they bring in a partner.

Two ways that goes.

In the first, the partner's developers write the code their own way. Different folder structure. Different naming. Comments that mention the partner. A handover doc on the partner's letterhead. Six months later the client's new CTO opens the repository and asks a simple question: who built this?

In the second, the partner works inside the agency's conventions from day one. Same repository, same review process, same tone in the pull requests. The client never needs to ask, because there's nothing that looks out of place.

Both cost about the same at the start. Only one of them is still a client a year later.

The agency owns the relationship, and a good partner makes that easier without being noticed.

Agency owners: when you bring in outside developers, what's the first thing you check in their code?""",
    hashtags=["#agencies", "#whitelabel"])

add(id="lp-thu-why2018", platform="linkedin_personal", day="Thu", pair=None, pillar="Founder story", hook="F3 Year-over-Year Pivot",
    kw=None, lang="english", angle="why I started Softnear in 2018 (NEEDS STORY)", check=None, needs_story=True,
    media=[], research="Section 5 (Stories wanted: why you started Softnear)", role="founder",
    content="""I started Softnear in 2018. Eight Christmas Eves later, here's the reason I still give when people ask why.

{{story: Why did you start Softnear in 2018? What were you doing before, and what made you decide to start your own company? 3-5 sentences in your own words.}}

{{story: Who was the first client, without naming them? What did they need, and what did you learn from that first project?}}

What hasn't changed since then is the kind of problem we like. A founder with an idea that's bigger than the budget. An agency with more work than developers. A business with a process that repeats a hundred times a day and nobody's had time to fix.

What has changed: we now build for clients in India, the USA, the UK and Europe, and the first conversation is less about code and more about what to leave out of version one.

If I could tell the 2018 version of me one thing, it would be this: {{story: one sentence of advice to yourself in 2018}}

Founders: what's the reason you started, the one you'd still give today?""",
    hashtags=[])

add(id="lp-fri-v1", platform="linkedin_personal", day="Fri", pair="S1xI5", pillar="Founder opinion", hook="F2 R.I.P. (variant: cut it in half)",
    kw=None, lang="english", angle="cut your January roadmap in half; v1 smaller than you want", check=None,
    media=[], research="Section 5 (January roadmaps, position 2)", role="founder (service mention 1 of 2)",
    content="""Cut your January roadmap in half. Then cut version one in half again.

Every year, the week after Christmas, founders write the plan for Q1. Every year it has too much in it. I've helped write a lot of those plans, and the pattern is the same.

The list starts with the one thing customers asked for. Then it grows: a dashboard for the team, a referral system, an admin panel with roles, notifications, a second language. Each one makes sense. Together they push launch from February to May.

Version one should be smaller than you want. The first real users will tell you which half of the list was wrong, and you only find out after launch.

Three questions I ask before anything goes on a version one list:

→ Will a paying customer notice if it's missing on day one?
→ Can a person do it by hand for the first 100 users?
→ Does anything else depend on it being built first?

If the answers are no, yes and no, it waits for version two.

The roadmap you can ship in eight weeks beats the one you'll defend in May.

Founders: what's one feature you're planning for Q1 that could wait?

P.S. If you're planning a build for 2027, we give a free cost and timeline estimate, in ranges, with the assumptions written down. Message me.""",
    hashtags=["#startups", "#MVP"])

add(id="lp-sat-trial", platform="linkedin_personal", day="Sat", pair="S13xI5", pillar="Founder opinion", hook="F12 Permission Slip",
    kw=None, lang="english", angle="you don't need five interview rounds; trial a developer for 7 days", check=None,
    media=["lp-sat-trial/slide-01.png"], research="Section 5 (January hiring, position 4)", role="founder (service mention 2 of 2)",
    content="""You don't need five interview rounds to hire a good developer in January. You need seven days of real work.

I say this as someone who has run a lot of interviews. They tell you how someone talks about code. They don't tell you how they work on yours.

What a trial week shows you that interviews don't:

→ the questions they ask on day one, before they write anything
→ whether they read the existing code or start rewriting it
→ how they report when they're stuck
→ what their first pull request looks like, and how they handle review

By Friday you know, because you've seen how they work with your team and your codebase.

Long hiring loops also cost you the best people. Good developers get offers in the time it takes to schedule round four.

So if January means hiring for you, shorten the loop. One conversation to check the basics, then a paid week on a real, small task. Decide on day seven.

Founders and engineering leads: how many rounds does your hiring process have right now?

P.S. This is how we place developers too: a 7-day risk-free trial, team onboarded within 72 hours. Message me if you're hiring in January.""",
    hashtags=["#hiring"])

add(id="lp-sun-quote", platform="linkedin_personal", day="Sun", pair=None, pillar="Founder opinion", hook="F18 False-Binary Dissolve",
    kw=None, lang="english", angle="the cheapest quote is usually missing a line", check=None,
    media=[], research="Section 5 (cheapest quote, position 7)", role="founder",
    content="""The cheapest software quote is usually missing a line, not a margin.

When a founder sends me three quotes and asks why ours isn't the lowest, the easy answers are both wrong. "We're better" isn't an answer. "They're cutting corners" might not be true.

So I read the cheapest quote line by line. Most of the time, the gap is something that isn't written down:

→ testing on real phones, not just a browser
→ the admin panel someone in the office will use every day
→ hosting, backups and who pays for them after launch
→ the handover: documentation, access, the source code in the client's own account
→ fixes in the first month after launch

None of these are extras. They're the parts you discover in month three, when the cheap quote turns into the expensive one.

A more useful question: which quote has the fewest things you'll pay for later?

My advice for anyone comparing quotes in January: put them side by side, line by line, and ask each vendor what's not included. The honest ones will tell you.

Founders: what's the line you found missing in a quote after you'd signed it?""",
    hashtags=["#startups"])

# ---------------- Instagram (all Hindi captions, R5) ----------------
add(id="ig-mon-rcm", platform="instagram", day="Mon", pair="S12xI9", pillar="Offer", hook="#19 The Deadline (static)",
    kw="RCM", lang="hindi", angle="1 Jan: RCM self-invoices need an IRN", check="Notification 04/2026-CT",
    media=["ig-mon-rcm/slide-01.png"], research="T4, R4 (Mon 19:30 stays a single)", role="proven (Mon single, slot kept)",
    content="""1 जनवरी 2027 से rcm e invoicing शुरू: RCM self-invoice पर भी IRN चाहिए।

ये उन फ़ैक्ट्री और ट्रेडिंग बिज़नेस के लिए है जो पहले से e-invoicing करते हैं।

अनरजिस्टर्ड सप्लायर का बिल, जैसे ट्रांसपोर्ट या लेबर, अक्सर काग़ज़ पर या WhatsApp फ़ोटो में आता है। महीने के आख़िर में कोई उसे टाइप करता है। 1 जनवरी के बाद IRN नहीं, तो input tax credit पर रिस्क।

हमारा तरीका: document AI हर बिल पढ़े, RCM वाले बिल अलग करे, और आपका अकाउंटेंट अप्रूव करे। टैक्स का फ़ैसला इंसान का, पढ़ने का काम AI का।

Comment RCM करो, फ़्री 20 मिनट की कॉल पर बात करते हैं।""",
    hashtags=["#rcm", "#einvoice", "#gst", "#manufacturing", "#documentai"], seo="rcm e invoicing,rcm,e-invoicing")

add(id="ig-tue-reel-clinic", platform="instagram", day="Tue", pair="S5xI7", pillar="Opinion", hook="#22 Contrarian Flip",
    kw="CLINIC", lang="hindi", angle="we build clinic websites, a website alone won't bring patients (net and water)", check=None,
    media=["reel-clinic/reel-hi.mp4", "reel-clinic/slide-01.png"], post_type="reel", reel="reel-clinic", research="T5, R2, R3", role="proven (S5, voiced opinion reel)",
    content="""Doctors, 2027 से पहले एक सच: अकेली clinic website से पेशेंट नहीं आते।

और ये हम कह रहे हैं, जो clinic websites बनाते हैं।

वेबसाइट जाल है। पानी तीन जगह है: एड, गूगल और सोशल मीडिया। न्यू ईयर पर लोग हेल्थ चेकअप के लिए फ़ोन पर clinic ढूंढते हैं। तब आपकी वेबसाइट पर टाइमिंग, doctor का नाम और booking बटन दिखना चाहिए।

जाल और पानी, दोनों चाहिए।

Comment CLINIC करो, आपकी clinic website पर फ़्री 20 मिनट की कॉल।""",
    hashtags=["#clinicwebsite", "#doctorwebsite", "#dentalclinic", "#healthcheckup", "#websitedesign"], seo="clinic website,doctor,booking")

add(id="ig-wed-reel-store", platform="instagram", day="Wed", pair="S6xI8", pillar="Opinion", hook="#23 The Statistic (EXPERIMENT: number on screen in frame 1)",
    kw="PRODUCT", lang="hindi", angle="60% of stores never recommended by AI; product pages AI can read", check="Recomaze 60%; Shopify AI orders 6.6x",
    media=["reel-store/reel-hi.mp4", "reel-store/slide-01.png"], post_type="reel", reel="reel-store", research="T1, R2, R5", role="experiment (stat-first frame 1; everything else as proven reels)",
    content="""Ecommerce स्टोर है? 60% ऑनलाइन स्टोर्स को AI ने एक बार भी रिकमेंड नहीं किया। 9,720 स्टोर्स की एक स्टडी में यही निकला।

इस क्रिसमस कस्टमर AI से पूछते हैं कि क्या खरीदें। AI सबसे बड़ा स्टोर नहीं चुनता, वो स्टोर चुनता है जिसका product page वो पढ़ सके।

दो काम आज ही करो: सीधा टाइटल और product description, क्या है और किसके लिए। और साफ़ लिखो कि ये कहां काम आता है और कहां नहीं।

Comment PRODUCT करो, आपके product pages पर फ़्री 20 मिनट की कॉल।""",
    hashtags=["#ecommerce", "#productdescription", "#onlinestore", "#shopify", "#aisearch"], seo="product description,ecommerce,AI")

add(id="ig-thu-reel-driver", platform="instagram", day="Thu", pair="S2xI4", pillar="Opinion", hook="#14 The Callout",
    kw="DRIVER", lang="hindi", angle="New Year's Eve tests your driver app: 3 must-haves", check="75 lakh NYE 2025 orders",
    media=["reel-driver/reel-hi.mp4", "reel-driver/slide-01.png"], post_type="reel", reel="reel-driver", research="T3, R2", role="proven (voiced reel)",
    content="""डिलीवरी बिज़नेस वालों, न्यू ईयर ईव पर आपके driver app का असली टेस्ट होता है।

पिछली बार दो बड़े डिलीवरी ऐप्स ने एक रात में 75 लाख ऑर्डर डिलीवर किए। आपका 31 दिसंबर छोटा होगा, पर टेस्ट वही है।

तीन चीज़ें ज़रूरी: नेटवर्क न हो तब भी ऐप चले, डिलीवरी का सबूत एक टैप में, और ड्राइवर को आज की कमाई साफ़ दिखे।

Comment DRIVER करो, आपके delivery app के लिए फ़्री कॉस्ट और टाइमलाइन एस्टिमेट।""",
    hashtags=["#deliveryapp", "#driverapp", "#logistics", "#appdevelopment", "#newyearseve"], seo="delivery app,driver app")

add(id="ig-fri-reel-agent", platform="instagram", day="Fri", pair="S8xI3", pillar="Opinion", hook="#3 Nobody Tells You",
    kw="AGENT", lang="hindi", angle="your AI agent needs an off switch and an approver", check="EY survey 99%/41%/6%",
    media=["reel-agent/reel-hi.mp4", "reel-agent/slide-01.png"], post_type="reel", reel="reel-agent", research="T2, R2", role="proven (voiced reel)",
    content="""Fintech में AI agent? 99% कंपनियों में इस साल कोई गड़बड़ हुई या होते-होते बची।

EY सर्वे, 1,754 लीडर्स। और ये कोई नहीं बताता: आपके AI agent को एक ऑफ़ स्विच चाहिए, और एक इंसान जो अप्रूव करे।

उसी सर्वे में सिर्फ़ 6% कंपनियां अपने agent को देख, रोक और सुधार सकती हैं।

दो नियम: AI ड्राफ़्ट करे, इंसान अप्रूव करे। और एक स्विच से हर agent रुक जाए।

Comment AGENT करो, फ़्री 20 मिनट की कॉल पर बात करते हैं।""",
    hashtags=["#aiagent", "#fintech", "#aiautomation", "#loanapp", "#aiforbusiness"], seo="ai agent,fintech")

add(id="ig-sat-store", platform="instagram", day="Sat", pair="S6xI8", pillar="Offer", hook="offer (static)",
    kw="PRODUCT", lang="hindi", angle="can AI read your product page? free 20-min call", check=None,
    media=["ig-sat-store/slide-01.png"], research="T1, R2 (Hindi caption: R5, the PRODUCT reel ran in Hindi on IG Wed)", role="proven (I8 offer)",
    content="""Online store चलाते हो? 1 मिनट का टेस्ट: किसी AI assistant से अपना प्रोडक्ट वैसे पूछो जैसे कस्टमर पूछता है।

आपका स्टोर आया? नहीं आया, तो ज़्यादातर गड़बड़ product description में होती है: अधूरा टाइटल, साइज़ और मटीरियल गायब, फ़ोटो पर कोई डिस्क्रिप्शन नहीं।

Softnear में हम ऐसे store pages बनाते हैं जो कस्टमर भी समझें, और AI भी।

Comment PRODUCT करो, आपके टॉप product pages पर फ़्री 20 मिनट की कॉल।""",
    hashtags=["#onlinestore", "#productdescription", "#ecommerce", "#d2cbrand", "#shopify"], seo="product description,online store")

add(id="ig-sun-clinic", platform="instagram", day="Sun", pair="S5xI7", pillar="Offer", hook="offer (static)",
    kw="CLINIC", lang="hindi", angle="timings, doctor, book button: free estimate", check=None,
    media=["ig-sun-clinic/slide-01.png"], research="T5, R2, R3 (Hindi caption: R5, the CLINIC reel ran in Hindi on IG Tue)", role="proven (S5 offer)",
    content="""Clinic या dental practice के doctor हैं? जनवरी 2027 में लोग हेल्थ चेकअप के लिए फ़ोन पर clinic ढूंढते हैं।

उन्हें तीन चीज़ें तुरंत दिखनी चाहिए: इस हफ़्ते की टाइमिंग, कौन से doctor कब बैठते हैं, और एक बुकिंग या WhatsApp बटन।

Softnear में हम ऐसी clinic websites बनाते हैं जो फ़ोन पर फटाफट खुलें।

Comment CLINIC करो, आपकी वेबसाइट के लिए फ़्री कॉस्ट और टाइमलाइन एस्टिमेट।""",
    hashtags=["#clinicwebsite", "#dentalclinic", "#doctorwebsite", "#websitedesign", "#healthcheckup"], seo="clinic website,doctor")

# ---------------- Facebook ----------------
add(id="fb-tue-reel-store", platform="facebook", day="Tue", pair="S6xI8", pillar="Opinion", hook="#23 The Statistic",
    kw="PRODUCT", lang="hindi", angle="online sellers: AI picks stores it can read", check="Recomaze 60%; Shopify AI orders 6.6x",
    media=["reel-store/reel-hi.mp4"], post_type="reel", reel="reel-store", research="T1, R2", role="proven (FB reel reuse, Hindi VO)",
    content="""ऑनलाइन बेचते हो? इस क्रिसमस बहुत से कस्टमर AI से पूछ रहे हैं कि क्या खरीदें।

एक स्टडी में 60% स्टोर्स को AI ने एक बार भी रिकमेंड नहीं किया। जो चुने गए, वो सबसे बड़े नहीं थे। उनके product page साफ़ थे: क्या है, किसके लिए है, साइज़, मटीरियल, सब लिखा हुआ।

आपके product pages में क्या लिखा है? Comment PRODUCT करो, फ़्री 20 मिनट की कॉल पर देखते हैं।""",
    hashtags=["#ecommerce", "#onlinebusiness"])

add(id="fb-wed-reel-clinic", platform="facebook", day="Wed", pair="S5xI7", pillar="Opinion", hook="#22 Contrarian Flip",
    kw="CLINIC", lang="hindi", angle="clinic owners: website is the net", check=None,
    media=["reel-clinic/reel-hi.mp4"], post_type="reel", reel="reel-clinic", research="T5, R2, R3", role="proven (S5, FB reel reuse)",
    content="""Clinic चलाते हैं? हम वेबसाइट बनाते हैं, और फिर भी कहेंगे: अकेली वेबसाइट से पेशेंट नहीं आते।

वेबसाइट जाल है, और पानी तीन जगह है: एड, गूगल और सोशल मीडिया। जनवरी में लोग फ़ोन पर हेल्थ चेकअप के लिए clinic ढूंढते हैं। जो वेबसाइट पर टाइमिंग, डॉक्टर और बुकिंग बटन देखते हैं, वही कॉल करते हैं।

आपकी clinic के पेशेंट कहां से आते हैं? Comment CLINIC करो, बात करते हैं।""",
    hashtags=["#clinic", "#websitedesign"])

add(id="fb-thu-rcm", platform="facebook", day="Thu", pair="S12xI9", pillar="Buyer pain + fix", hook="plain-language deadline",
    kw="RCM", lang="english", angle="manufacturers: RCM bills need an IRN from 1 January", check="Notification 04/2026-CT",
    media=["fb-thu-rcm/slide-01.png"], research="T4, R1", role="proven",
    content="""Run a factory or trading business that already does e-invoicing? From 1 January, the self-invoices you make for reverse-charge bills need an IRN too.

These are the bills from unregistered suppliers: the transporter, the labour contractor, the local repair shop. They usually come on paper or as a WhatsApp photo, and someone types them in at month-end. From January, a missed one can put your input tax credit at risk.

We set up simple systems where AI reads each bill, flags the RCM ones, and your accountant approves before the IRN is generated.

Who handles these bills in your business today? Comment RCM and we'll call you back for a free 20-minute chat.""",
    hashtags=["#GST", "#smallbusiness"])

add(id="fb-fri-reel-driver", platform="facebook", day="Fri", pair="S2xI4", pillar="Opinion", hook="#14 The Callout",
    kw="DRIVER", lang="hindi", angle="delivery business: NYE tests your driver app", check="75 lakh NYE 2025 orders",
    media=["reel-driver/reel-hi.mp4"], post_type="reel", reel="reel-driver", research="T3, R2", role="proven (FB reel reuse)",
    content="""डिलीवरी, कूरियर या ग्रोसरी डिलीवरी का बिज़नेस है? 31 दिसंबर की रात आपके ड्राइवर ऐप का असली टेस्ट है।

बेसमेंट में नेटवर्क नहीं, डिलीवरी का सबूत लेने में चार स्क्रीन, और कमाई अगले दिन दिखे, तो ड्राइवर ऑफ़िस में फ़ोन करते रहते हैं।

आपके ऐप में सबसे पहले क्या टूटता है? Comment DRIVER करो, फ़्री कॉस्ट और टाइमलाइन एस्टिमेट के लिए।""",
    hashtags=["#deliveryapp", "#logistics"])

add(id="fb-sat-agent", platform="facebook", day="Sat", pair="S8xI3", pillar="Offer", hook="plain-language question",
    kw="AGENT", lang="english", angle="loan and payment businesses: AI agent off switch", check="EY survey 99%/6%",
    media=["fb-sat-agent/slide-01.png"], research="T2, R1", role="proven",
    content="""Using AI to answer customers or check documents in your loan, payment or finance business? Give it an off switch first.

In a new EY survey, almost every company using AI agents had a problem or a near miss this year. Only 6% could watch, stop and undo what their agents did.

Our rule is simple: the AI drafts, a person approves anything that moves money. Refunds, limits and loan decisions always go to a human.

What would you never let AI decide on its own? Comment AGENT for a free 20-minute call.""",
    hashtags=["#fintech", "#AI"])

add(id="fb-sun-store", platform="facebook", day="Sun", pair="S6xI8", pillar="Offer", hook="offer",
    kw="PRODUCT", lang="hindi", angle="online sellers: product pages AI can read, free call", check=None,
    media=["fb-sun-store/slide-01.png"], research="T1, R2 (Hindi caption: R5, the PRODUCT reel ran in Hindi on FB Tue)", role="proven",
    content="""ऑनलाइन बेचने वालों के लिए एक छोटा टेस्ट: किसी AI assistant से अपना प्रोडक्ट वैसे पूछो, जैसे कस्टमर पूछता है।

आपका स्टोर आया? नहीं आया, तो product page देखो: टाइटल में साफ़ लिखा है क्या है और किसके लिए? साइज़, मटीरियल, स्टॉक भरा है?

Softnear में हम ऐसे store pages बनाते हैं जो कस्टमर भी समझें और AI भी। Comment PRODUCT करो, फ़्री 20 मिनट की कॉल।""",
    hashtags=["#onlinebusiness", "#ecommerce"])

# ---------------- Threads (English, <=500 chars) ----------------
add(id="th-mon-agent", platform="threads", day="Mon", pair="S8xI3", pillar="Opinion", hook="question",
    kw=None, lang="english", angle="what would you never let an AI agent approve", check="EY survey 41%/6%",
    media=[], research="T2, R6", role="-",
    content="""41% of companies using AI agents let them approve big business decisions. Only 6% can stop and undo what those agents do (EY survey, last week).

I'm curious where people draw the line.

What's the one decision in your business you'd never let an AI agent make on its own?""",
    hashtags=["#AI"])

add(id="th-tue-driver", platform="threads", day="Tue", pair="S2xI4", pillar="Opinion", hook="question",
    kw=None, lang="english", angle="what breaks first on your busiest night", check="75 lakh NYE 2025 orders",
    media=["th-tue-driver/slide-01.png"], research="T3, R6", role="-",
    content="""Last New Year's Eve, two of India's biggest delivery apps did 75 lakh orders in one night.

Your 31 December is smaller, but the driver app gets the same test.

Delivery folks: what breaks first on your busiest night? No signal, proof of delivery, or payouts?""",
    hashtags=["#logistics"])

add(id="th-wed-rcm", platform="threads", day="Wed", pair="S12xI9", pillar="Opinion", hook="question",
    kw="RCM", lang="english", angle="who catches the first RCM bill on 1 Jan", check="Notification 04/2026-CT",
    media=[], research="T4, R6", role="-",
    content="""From 1 January, RCM self-invoices need an IRN if your firm is already on e-invoicing.

The portal isn't the hard part. The transporter's paper slip and the WhatsApp photo of a labour bill are.

Finance people: who in your team will spot the first RCM bill of 2027? DM us RCM if the honest answer is "not sure".""",
    hashtags=["#GST"])

add(id="th-thu-store", platform="threads", day="Thu", pair="S6xI8", pillar="Opinion", hook="question",
    kw=None, lang="english", angle="ask an AI for your product: did your store show up", check="Recomaze 60%",
    media=["th-thu-store/slide-01.png"], research="T1, R6", role="-",
    content="""Small test for store owners this Christmas week.

Ask an AI assistant for the thing you sell, the way a customer would.

In one study, 60% of online stores never got recommended. Not once.

Did yours show up? And what did the AI say about it?""",
    hashtags=["#ecommerce"])

add(id="th-fri-clinic", platform="threads", day="Fri", pair="S5xI7", pillar="Opinion", hook="opinion + question",
    kw="CLINIC", lang="english", angle="clinic websites: the net needs water", check=None,
    media=[], research="T5, R3, R6 (our 'net' line got replies before)", role="-",
    content="""We build clinic websites, and we still say it: a website alone won't bring patients.

It's a net. Ads, Google and social media are the water.

Doctors and clinic owners: where do most of your new patients come from right now? DM us CLINIC if you don't know.""",
    hashtags=["#healthcare"])

add(id="th-sat-byhand", platform="threads", day="Sat", pair=None, pillar="Opinion", hook="question",
    kw=None, lang="english", angle="one task your team did by hand 50 times this year", check=None,
    media=[], research="R6 (position 3: AI where a process repeats)", role="-",
    content="""Year-end question for founders and ops people.

What's one task your team did by hand at least 50 times this year?

That's usually where automation pays for itself, not in the flashy demo.""",
    hashtags=[])

add(id="th-sun-driver", platform="threads", day="Sun", pair="S2xI4", pillar="Opinion", hook="question",
    kw=None, lang="english", angle="proof of delivery: photo, OTP or signature", check=None,
    media=[], research="T3, R6", role="-",
    content="""Four days to New Year's Eve.

If you run deliveries: how do your drivers prove a delivery today? Photo, OTP, signature, or a phone call to the office?

The answer usually tells you where January's disputes will come from.""",
    hashtags=["#logistics"])


def title(p):
    pair = p["pair"] or "none"
    if p["platform"] == "linkedin_personal" and not p["pair"]:
        pair = "Personal"
    kwd = p["kw"] or "none"
    t = f"W52 – {pair} – {p['pillar']} – {p['angle']} – keyword {kwd} – {p['lang'].capitalize()}"
    if p.get("needs_story"):
        t += " – NEEDS STORY"
    if p.get("check"):
        t += f" – CHECK: {p['check']}"
    return t[:200]


def build():
    out = []
    (W / "copy").mkdir(exist_ok=True)
    for p in P:
        rw = W / "src" / "rw" / f"{p['id']}.txt"
        if rw.exists():
            p["content"] = rw.read_text().strip()
        plat = p["platform"]; date = DATES[p["day"]]
        wd = list(DATES).index(p["day"])
        tm = WEEKEND.get(plat, TIME[plat]) if wd >= 5 else TIME[plat]
        svc, ind = (p["pair"].split("x") if p["pair"] else ("", ""))
        link = ""
        if svc:
            link = f"https://softnear.com{PAGES.get(svc, '/services')}?utm_source={plat}&utm_medium=social&utm_campaign={date}-{svc}-{ind}"
        brief = [f"Research: {p['research']} (see 2026-12/week-12-21/research.md). Formula/hook: {p['hook']}. Plan role: {p['role']}."]
        if p.get("reel"):
            r = p["reel"]
            brief.append(f"Reel {r}: {'reel-hi.mp4 (Hindi VO + music)' if p['lang']=='hindi' or plat in ('instagram','facebook') else 'reel-en.mp4 (English VO + music)'}; on-screen text English. Script, both voiceovers and beat sheet: 2026-12/week-12-21/{r}/script.md (frame by frame, recordable face-to-camera).")
            brief.append("VO lines (EN): " + " / ".join((W / r / "vo-en.txt").read_text().strip().splitlines()))
            brief.append("VO lines (HI): " + " / ".join((W / r / "vo-hi.txt").read_text().strip().splitlines()))
        else:
            spec = json.loads((W / "week.json").read_text())
            for m in p["media"]:
                pid = m.split("/")[0]
                for q in spec["posts"]:
                    if q["id"] == pid:
                        for i, s in enumerate(q["slides"], 1):
                            txt = " / ".join(str(s.get(k)) for k in ("eyebrow", "big", "title", "sub", "body") if s.get(k))
                            if s.get("items"): txt += " / items: " + "; ".join(x["text"] for x in s["items"])
                            if s.get("chips"): txt += " / chips: " + ", ".join(c.lstrip("?") for c in s["chips"])
                            brief.append(f"Slide {i}: {txt.replace('==','')}")
                            brief.append(f"Alt text: {s.get('title','').replace('==','')} (Softnear brand card, blue and yellow on white).")
                        break
        k = (p["pair"] or "x").split("x")
        for key, src in SRC.items():
            pass
        src_key = {"S6xI8": "A", "S5xI7": "B", "S8xI3": "C", "S2xI4": "D", "S12xI9": "E"}.get(p["pair"])
        if src_key and p.get("check"):
            brief.append("Source (CHECK): " + SRC[src_key])
        if p.get("needs_story"):
            brief.append("NEEDS STORY: replace every {{story: ...}} with the co-founder's own words before approving; then add the story to _system/founder-stories.md.")
        post = {"campaign": CAMPAIGN, "platform": plat, "scheduled_at": f"{date} {tm}", "title": title(p),
                "service": svc, "industry": ind, "pillar": p["pillar"], "hook": p["hook"].split(" (")[0],
                "lead_keyword": p["kw"] or "", "language": p["lang"], "content": p["content"].strip(),
                "hashtags": p["hashtags"], "first_comment": "", "link_url": "",
                "media_urls": [RAW + m for m in p["media"]], "post_type": p.get("post_type", "post"),
                "media_brief": "\n".join(brief), "_id": p["id"]}
        if plat == "linkedin" and link:
            post["first_comment"] = f"More on how we work: {link}"
        if plat == "linkedin_personal" and link:
            post["first_comment"] = f"Details: {link}"
        if plat == "facebook" and link:
            post["link_url"] = link
        out.append(post)
        (W / "copy" / f"{p['id']}.txt").write_text(p["content"].strip() + "\n")
    (W / "postdesk.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
    return out


if __name__ == "__main__":
    o = build()
    from collections import Counter
    print(len(o), Counter(x["platform"] for x in o))
    for x in o:
        n = len(x["content"])
        flag = ""
        if x["platform"] == "threads" and n > 500: flag = " OVER 500"
        if x["platform"] in ("linkedin", "linkedin_personal") and x["post_type"] != "reel" and not 900 <= n <= 1500: flag = " LI LENGTH"
        if x["platform"] == "facebook" and not 300 <= n <= 700: flag = " FB LENGTH"
        print(x["_id"], x["scheduled_at"], n, flag)
