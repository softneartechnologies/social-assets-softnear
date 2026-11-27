#!/usr/bin/env python3
"""Single source for the week of 2026-11-30 (W49): copy, slides and PostDesk fields.

    python3 posts.py            # writes ../week.json, copy/*.txt and ../postdesk.json
"""
import json
from pathlib import Path

WEEK = "2026-11-30"
W = "W49"
CAMPAIGN = f"Week of {WEEK}"
HERE = Path(__file__).resolve().parent
FOLDER = "2026-11/week-11-30"
RAW = f"https://raw.githubusercontent.com/softneartechnologies/social-assets-softnear/main/{FOLDER}"
DAYS = {"mon": "2026-11-30", "tue": "2026-12-01", "wed": "2026-12-02", "thu": "2026-12-03",
        "fri": "2026-12-04", "sat": "2026-12-05", "sun": "2026-12-06"}
TIME = {"linkedin": ("13:30", "10:30"), "linkedin_personal": ("18:30", "18:30"), "instagram": ("19:30", "19:30"),
        "facebook": ("18:30", "11:00"), "threads": ("12:30", "12:30")}
PAGES = {"S1": "/services/web-development", "S2": "/services/mobile-app-development", "S8": "/services/ai-development",
         "S9": "/services/ui-ux-design", "S10": "/digital-marketing/white-label-seo", "S13": "/hire"}


def utm(platform, s, i):
    src = {"linkedin_personal": "linkedin"}.get(platform, platform)
    return f"https://softnear.com{PAGES.get(s, '/services')}?utm_source={src}&utm_medium=social&utm_campaign={WEEK}-{s}-{i}"


# ---------------------------------------------------------------- sources (CHECK facts)
SRC = {
    "adobe_mobile": "Adobe: 57% of US Cyber Monday 2025 online sales were on mobile ($14.25B total). Via https://www.clickpost.ai/en-us/blog/black-friday-cyber-monday-statistics and https://explodingtopics.com/blog/cyber-monday-stats (original: news.adobe.com, Dec 2025)",
    "adobe_ai": "Adobe: traffic from AI assistants to US retail sites up 670% on Cyber Monday 2025 YoY. Via https://explodingtopics.com/blog/cyber-monday-stats and https://www.ringly.io/blog/shopify-bfcm-statistics-2026",
    "baymard": "Baymard Institute: 70.22% average cart abandonment (50 studies); extra costs the #1 checkout-abandonment reason; 19% don't trust the site with card details (already in content-library.md, 2026-11-08)",
    "rbi": "RBI MPC meets 2-4 Dec 2026, decision expected 4 Dec; repo rate 5.50% after the 7 Oct 2026 hike. Via https://www.potoosresearch.in/news/rbi-mpc-meeting-2-to-4-december-2026/ and https://www.loanrepo.in/rbi-policy-dates-2026.html",
    "cait": "CAIT estimate: ~52 lakh weddings in India between 21 Nov and 15 Dec 2026. Via https://www.boldsky.com/insync/india-winter-wedding-season-2026-52-lakh-weddings-173725.html (trade-body estimate)",
    "dpdp": "DPDP Rules 2025 (G.S.R. 846(E), 13 Nov 2025): Consent Manager rule from 13 Nov 2026; rules 3, 5-16, 22, 23 (notice, security safeguards, breach intimation, rule 10 verifiable parental consent for children) from 13 May 2027. Via https://legismith.com/dpdp-rules-2025-timeline/ , https://dpdpa.com/dpdparules/rule10.html , https://www.maheshwariandco.com/blog/dpdp-consent-manager-framework-november-2026/",
    "vembu": "Sridhar Vembu (Zoho) on AI and coding jobs: https://yourstory.com/2026/10/ai-could-outperform-coders-in-months-zoho-sridhar-vembu",
}

# ---------------------------------------------------------------- reels (shared by IG / FB / LI)
REELS = {
    "reel-venue": dict(pair=("S8", "I6"), music="warm", hook="#17 Head To Head", hook_score="56.0 OK (spoken); on-screen version 79.3 STRONG", keyword="VENUE", src=["cait"], frames=[
        ({"kind": "statement", "eyebrow": "Wedding venues & hotels", "title": "Form vs WhatsApp. ==First reply wins.==", "sub": "Wedding season is on."},
         "Form or WhatsApp? The first reply wins the wedding.",
         "फ़ॉर्म या WhatsApp? शादी की बुकिंग पहले जवाब से मिलती है।"),
        ({"kind": "statement", "eyebrow": "The enquiry", "title": "\"Is 12 December free?\" ==Again.==", "sub": "Date, guests, rooms, parking. All day."},
         "Is the twelfth free? Guests? Rooms? Parking? All day long. And couples book whoever replies first.",
         "12 तारीख फ्री है? गेस्ट? रूम? पार्किंग? दिन भर। और कपल उसी को चुनते हैं, जो पहले जवाब दे।"),
        ({"kind": "statement", "eyebrow": "What AI does", "title": "Checks the calendar. ==Drafts the reply.==", "sub": "Date, hall, capacity, rooms."},
         "AI checks your booking calendar and drafts the reply.",
         "AI आपका बुकिंग कैलेंडर चेक करता है, और जवाब ड्राफ्ट करता है।"),
        ({"kind": "statement", "eyebrow": "The guardrail", "title": "Rates and holds: ==your team approves.==", "sub": "Nothing is promised without you."},
         "Rates and date holds? Your team approves before anything is sent.",
         "रेट और डेट होल्ड? भेजने से पहले आपकी टीम अप्रूव करती है।"),
        ({"kind": "statement", "eyebrow": "Your team", "title": "Keeps the ==site visits.==", "sub": "And the calls that close the booking."},
         "Your team keeps the site visits, and the calls that close the booking.",
         "साइट विज़िट और बुकिंग पक्की करने वाली कॉल, आपकी टीम के पास।"),
        ({"kind": "cta", "eyebrow": "AI automations", "title": "Comment ==VENUE==", "body": "Free 20-minute call on your WhatsApp enquiries.", "button": "Comment VENUE"},
         "Comment VENUE. At Softnear, we build AI that drafts the reply while you're busy.",
         "कमेंट करो VENUE। Softnear में हम ऐसा AI बनाते हैं, जो बिज़ी टाइम में जवाब ड्राफ्ट करे।"),
    ]),
    "reel-aisearch": dict(pair=("S10", "I8"), music="drive", hook="#24 The Reveal", hook_score="77.8 STRONG", keyword="FOUND", src=["adobe_ai"], frames=[
        ({"kind": "statement", "eyebrow": "Online stores & D2C", "title": "ChatGPT picks stores now. ==Can it read yours?==", "sub": "Shoppers ask AI before they buy."},
         "ChatGPT picks stores now. You could lose yours.",
         "अब ChatGPT स्टोर चुनता है। आपका स्टोर छूट सकता है।"),
        ({"kind": "stat", "eyebrow": "Cyber Monday 2025", "big": "+670%", "title": "visits from AI assistants", "body": "To US retail sites, year on year. Source: Adobe."},
         "Last Cyber Monday, visits from AI assistants to US stores went up six hundred and seventy percent.",
         "पिछले Cyber Monday पर, AI असिस्टेंट से US स्टोर्स पर विज़िट 670 परसेंट बढ़ीं।"),
        ({"kind": "statement", "eyebrow": "Fix 1", "title": "Product pages that ==answer questions.==", "sub": "Size, material, delivery, returns."},
         "Write product pages that answer real questions. Size, delivery, returns.",
         "प्रोडक्ट पेज ऐसे लिखो, जो असली सवालों का जवाब दें। साइज़, डिलीवरी, रिटर्न।"),
        ({"kind": "statement", "eyebrow": "Fix 2", "title": "Structured data ==on every product.==", "sub": "Price, stock and reviews a machine can read."},
         "Add structured data, so price, stock and reviews are readable.",
         "स्ट्रक्चर्ड डेटा लगाओ, ताकि प्राइस, स्टॉक और रिव्यू पढ़े जा सकें।"),
        ({"kind": "statement", "eyebrow": "Fix 3", "title": "Get ==mentioned elsewhere.==", "sub": "Reviews, guides and lists AI already trusts."},
         "And get mentioned on the sites AI already trusts. Reviews, guides, lists.",
         "और उन साइट्स पर नाम आए, जिन पर AI पहले से भरोसा करता है।"),
        ({"kind": "cta", "eyebrow": "SEO for online stores", "title": "Comment ==FOUND==", "body": "Free 20-minute call: how your store shows up on Google and in AI search.", "button": "Comment FOUND"},
         "Comment FOUND. At Softnear, we make stores easy to find, on Google and in AI answers.",
         "कमेंट करो FOUND। Softnear में हम स्टोर को गूगल और AI, दोनों पर ढूंढने लायक बनाते हैं।"),
    ]),
    "reel-emi": dict(pair=("S2", "I3"), music="uplift", hook="#16 The Verbatim Question", hook_score="77.8 STRONG", keyword="EMI", src=["rbi"], frames=[
        ({"kind": "statement", "eyebrow": "Lenders & loan apps", "title": "\"Will my ==EMI change?==\"", "sub": "RBI decides on 4 December."},
         "Will my EMI change? Your app should say.",
         "मेरी EMI बदलेगी? आपका ऐप ये बताए।"),
        ({"kind": "statement", "eyebrow": "The weekend after", "title": "The question lands ==on Saturday.==", "sub": "Calls, WhatsApp, branch visits."},
         "RBI decides on the fourth of December. If your app can't answer, borrowers call you that weekend.",
         "RBI का फ़ैसला 4 दिसंबर को है। ऐप जवाब नहीं देगा, तो उसी वीकेंड कॉल आएंगे।"),
        ({"kind": "statement", "eyebrow": "Fix 1", "title": "Answer it ==on the loan screen.==", "sub": "Fixed or floating. Next EMI. What changes."},
         "Put the answer on the loan screen. Fixed or floating, next EMI, what changes.",
         "जवाब लोन स्क्रीन पर दिखाओ। फ़िक्स्ड या फ़्लोटिंग, अगली EMI, क्या बदलेगा।"),
        ({"kind": "statement", "eyebrow": "Fix 2", "title": "One message, ==before they ask.==", "sub": "Sent once your rates are updated."},
         "Send one in-app message before they ask, once your rates are updated.",
         "पूछने से पहले एक इन-ऐप मैसेज भेजो, जैसे ही रेट अपडेट हों।"),
        ({"kind": "statement", "eyebrow": "Your team", "title": "Support keeps ==the real cases.==", "sub": "Hardship, disputes, restructuring."},
         "Your support team keeps the real cases. Hardship, disputes, restructuring.",
         "आपकी सपोर्ट टीम के पास रहें असली केस। हार्डशिप, डिस्प्यूट, रीस्ट्रक्चरिंग।"),
        ({"kind": "cta", "eyebrow": "Loan app development", "title": "Comment ==EMI==", "body": "Free 20-minute call on your loan app.", "button": "Comment EMI"},
         "Comment EMI. At Softnear, we build loan apps that answer before borrowers ask.",
         "कमेंट करो EMI। Softnear में हम ऐसे लोन ऐप बनाते हैं, जो बॉरोअर के पूछने से पहले जवाब दें।"),
    ]),
    "reel-checkout": dict(pair=("S9", "I8"), music="drive", hook="#23 The Statistic", hook_score="62.6 OK", keyword="CHECKOUT", src=["adobe_mobile", "baymard"], frames=[
        ({"kind": "statement", "eyebrow": "Online stores & Shopify", "title": "57% of Cyber Monday sales ==were on a phone.==", "sub": "Source: Adobe, 2025."},
         "Fifty-seven percent of Cyber Monday sales were lost or won on phones.",
         "Cyber Monday की 57 परसेंट सेल फ़ोन पर बनी या बिगड़ी।"),
        ({"kind": "statement", "eyebrow": "The leak", "title": "7 in 10 carts ==never pay.==", "sub": "Baymard: 70% cart abandonment."},
         "Seven out of ten shoppers add to cart. And leave without paying.",
         "दस में से सात शॉपर कार्ट में डालते हैं, और बिना पे किए चले जाते हैं।"),
        ({"kind": "statement", "eyebrow": "Fix 1", "title": "Guest checkout. ==No forced account.==", "sub": "Let them pay first."},
         "Let them check out as a guest. No forced account.",
         "गेस्ट चेकआउट दो। ज़बरदस्ती अकाउंट मत बनवाओ।"),
        ({"kind": "statement", "eyebrow": "Fix 2", "title": "Address ==autocomplete.==", "sub": "Less typing on a small screen."},
         "Autocomplete the address. Less typing on a small screen.",
         "एड्रेस ऑटोकम्प्लीट करो। छोटी स्क्रीन पर कम टाइपिंग।"),
        ({"kind": "statement", "eyebrow": "Fix 3", "title": "Show the ==full price early.==", "sub": "Surprise costs kill sales."},
         "Show delivery and the full price early. Surprise costs kill sales.",
         "डिलीवरी और पूरा प्राइस पहले दिखाओ। सरप्राइज़ कॉस्ट सेल मार देती है।"),
        ({"kind": "cta", "eyebrow": "Checkout UX design", "title": "Comment ==CHECKOUT==", "body": "Free 20-minute call on your Shopify checkout.", "button": "Comment CHECKOUT"},
         "Comment CHECKOUT. At Softnear, we design checkouts people finish on a phone.",
         "कमेंट करो CHECKOUT। Softnear में हम ऐसे चेकआउट डिज़ाइन करते हैं, जो फ़ोन पर पूरे हों।"),
    ]),
}

# ---------------------------------------------------------------- posts
# each: id, day, platform, type, pair (S,I) or None, pillar, hook, angle, keyword, lang, content, hashtags,
#       media: {"reel": name} | {"slides": [...]}, extra brief, src keys, flags (title suffix)
P = []
add = P.append

# ======================= LinkedIn company (linkedin) =======================
add(dict(id="li-mon-checkout", day="mon", platform="linkedin", type="post", pair=("S9", "I8"), pillar="Buyer pain + fix",
    hook="F19 Anecdote-Meets-Evidence", angle="Cyber Monday mobile checkout", keyword="CHECKOUT", lang="english", src=["adobe_mobile", "baymard"],
    research="T1, R3", hashtags=["#ecommerce", "#Shopify"],
    content="""57% of last year's Cyber Monday sales in the US were made on a phone, and today is Cyber Monday again.

When we look at a store's checkout, the first thing we do is buy from it on a phone. Most stores are built and tested on a laptop, then bought from with one thumb.

Turns out the numbers were measured already:

→ 57% of US Cyber Monday 2025 online sales were on mobile (Adobe)
→ about 70% of carts are abandoned before payment (Baymard, 50 studies)
→ extra costs shown late are the top reason shoppers quit at checkout (Baymard)

So the leak is rarely the ads. It's the last four screens.

What we change first on a phone checkout, in this order:

1. Guest checkout on, account creation after payment
2. Address autocomplete and the right keyboard for each field
3. Delivery charge and full price visible before the payment step
4. UPI, wallets and card on one screen for Indian stores; Apple Pay and Shop Pay for US stores

None of it needs a redesign of the store. It needs someone to buy from it on a cheap Android phone on mobile data and write down every moment they hesitate.

If you run a Shopify or D2C store, which step on your checkout loses the most people?

P.S. If you'd like a second pair of eyes on it, DM us CHECKOUT for a free 20-minute call. The link to our UI/UX page is in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Online stores & Shopify", "title": "57% of Cyber Monday sales ==were on a phone.==",
             "sub": "Is your checkout built for one thumb?", "chips": ["Guest checkout", "Address autocomplete", "?Full price early"]}]))

add(dict(id="li-tue-venue", day="tue", platform="linkedin", type="post", pair=("S8", "I6"), pillar="Buyer pain + fix",
    hook="F12 Permission Slip", angle="wedding-season WhatsApp enquiries, AI drafts, team approves", keyword="VENUE", lang="english", src=["cait"],
    research="T4, R3", hashtags=["#hospitality", "#AIautomation"],
    content="""Between 21 November and 15 December, India is expected to host around 52 lakh weddings (CAIT's estimate). If you run a banquet hall, a resort or a wedding hotel, you already know what that looks like on WhatsApp.

"Is 12 December free?"
"How many guests does the lawn take?"
"Do you have 20 rooms for the family?"
"Is parking included?"

The same five questions, from dozens of families, at 11 at night.

You're allowed to stop typing those answers by hand.

Not by handing your bookings to a chatbot. The version we'd build for a venue is quieter than that. An AI agent reads the WhatsApp message, checks your booking calendar and hall capacity, and drafts the reply. Someone on your team reads it and taps send.

Anything that commits you stays with a person: a rate, a discount, a date hold, a deposit. The agent never blocks a date on its own.

Your sales team keeps what actually closes a wedding booking: the site visit, the call with the family, the negotiation.

The couple who asked at 11 pm gets an answer before they ask the next venue. That's most of the advantage in peak season.

Venue and hotel owners: which enquiry does your team answer most often in December?

P.S. DM us VENUE for a free 20-minute call on your WhatsApp enquiries. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Wedding venues & hotels", "title": "\"Is 12 December free?\" ==Again.==",
             "sub": "AI checks your calendar and drafts the reply. Your team approves rates and holds.", "chips": ["Reads WhatsApp", "Checks the calendar", "?Your team approves"]}]))

add(dict(id="li-wed-aisearch", day="wed", platform="linkedin", type="post", pair=("S10", "I8"), pillar="Buyer pain + fix",
    hook="F9 Curiosity-Gap (pays off in line 3)", angle="AI assistants now send shoppers; AI search optimization for stores", keyword="FOUND", lang="english", src=["adobe_ai"],
    research="T2, R4", hashtags=["#SEO", "#ecommerce"],
    content="""Last Cyber Monday, a new kind of visitor showed up on US store sites.

It didn't come from Google or from an ad.

Adobe measured visits from AI assistants to US retail sites up 670% on Cyber Monday 2025, year on year. The shopper asked ChatGPT or Gemini what to buy, and the assistant sent them to a store.

The question for an online store owner is simple: when someone asks an assistant for "the best cotton kurta under 2,000" or "a gift for a runner", does your store come up?

"AI search optimization" is now a 4,400-a-month search in the US alone, so plenty of owners are asking the same thing.

In our view, three things decide whether an assistant can use your store:

1. Product pages that answer the questions people ask out loud. Size, fabric, delivery time, returns, written as sentences rather than only as a spec table.
2. Structured data on every product, so price, stock and reviews are readable by a machine and not only by a person.
3. Mentions on the pages assistants already trust: reviews, buying guides, comparison lists.

The good news is that it's the same work good SEO always needed. The bad news is that a store with thin product pages is now invisible in two places instead of one.

Have you checked what an AI assistant says when someone asks it for a store like yours?

P.S. DM us FOUND for a free 20-minute call on how your store shows up on Google and in AI answers. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Online stores & D2C", "title": "Shoppers ask ==ChatGPT== first.",
             "sub": "Visits from AI assistants to US stores: +670% on Cyber Monday 2025 (Adobe).", "chips": ["Answer-first product pages", "Structured data", "?Mentions AI trusts"]}]))

add(dict(id="li-thu-emi", day="thu", platform="linkedin", type="carousel", pair=("S2", "I3"), pillar="How we build / AI in real software",
    hook="F11 Emotional Cold-Open (scenario)", angle="RBI decision Fri 4 Dec: the loan app should answer 'will my EMI change?'", keyword="EMI", lang="english", src=["rbi"],
    research="T3, R3, R5", hashtags=["#fintech", "#lending"],
    content="""It's Friday night, 4 December. A borrower has just read a headline about the RBI's decision and opens your loan app.

They want one answer: will my EMI change?

If the app shows only the outstanding amount and a "Pay now" button, they'll call your support line on Saturday. So will a lot of other people.

The RBI's Monetary Policy Committee meets from 2 to 4 December. Whatever it decides, the questions land on lenders, not on the RBI.

It's a small product decision with a big support cost. This is how we'd design the loan screen for that weekend, screen by screen in the slides:

1. Fixed or floating, in plain words, on the loan card itself
2. The next EMI date and amount, and whether it is about to change
3. If it changes: the new EMI or the new tenure, and from which date
4. One in-app message, sent once your rates are actually updated, never before
5. A "talk to us" path that goes straight to a person for hardship or restructuring

None of this needs AI or a new platform. It needs the loan system's rate data to reach the app the same day, and a screen designed for a worried person rather than for a dashboard demo.

If you're on a lending product or ops team: what does your app show a borrower the day after a rate decision?

P.S. DM us EMI for a free 20-minute call on your loan app. Link in the first comment.""",
    slides=[
        {"kind": "headline", "eyebrow": "Lenders & loan apps", "title": "\"Will my ==EMI change?==\"", "sub": "RBI decides on 4 December. Your app should answer before support does.", "chips": ["Fixed or floating", "Next EMI", "?What changes"]},
        {"kind": "point", "eyebrow": "Screen 1", "title": "Say ==fixed or floating== on the loan card", "body": "In plain words, right where the borrower looks first."},
        {"kind": "point", "eyebrow": "Screen 2", "title": "Show the ==next EMI==, date and amount", "body": "And a clear line when it is about to change."},
        {"kind": "point", "eyebrow": "Screen 3", "title": "If it changes: ==new EMI or new tenure==", "body": "From which date, and what the borrower can choose."},
        {"kind": "point", "eyebrow": "Message", "title": "One message, ==after rates update==", "body": "Never before your loan system has the new numbers."},
        {"kind": "cta", "eyebrow": "Loan app development", "title": "DM us ==EMI==", "body": "Free 20-minute call on your loan app. Link in the first comment.", "button": "DM EMI"},
    ]))

add(dict(id="li-fri-dpdp", day="fri", platform="linkedin", type="post", pair=("S1", "I2"), pillar="Offer",
    hook="F3 Year-over-Year Pivot", angle="DPDP: the admission form becomes a consent record by 13 May 2027", keyword="CONSENT", lang="english", src=["dpdp"],
    research="T5, R4", hashtags=["#DPDP", "#edtech"],
    content="""In 2026, a school's online admission form was a lead form.

By 13 May 2027, it's a consent record.

That's the date most of the DPDP Rules 2025 start to apply: notices, consent, security safeguards, breach reporting to the Data Protection Board, and rule 10, verifiable consent from a parent before processing a child's personal data. The Consent Manager rule already applied from 13 November 2026.

For schools, coaching institutes and ed-tech platforms, almost every student is a child under the Act. And student data lives in more places than anyone lists: the admission form, the fee portal, the parent app, the WhatsApp group, the spreadsheet the counsellor exports every evening.

The legal review is your lawyer's job. The software work is ours, and it's more concrete than it sounds:

1. A plain notice on every form that collects data, in the language parents read
2. A parent consent step that is recorded, with a date and a way to withdraw it
3. Collect less: drop the fields nobody uses
4. Access by role, so a counsellor doesn't see fee records
5. A log, so you can tell the Board what happened if something leaks

Five and a half months is enough to do this properly, if the portal work starts in December and not in April.

Schools and ed-tech teams: which system holds the most student data that nobody has mapped yet?

P.S. DM us CONSENT for a free 20-minute call and a cost and timeline estimate for the portal work. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Schools, coaching & ed-tech", "title": "Your admission form is now ==a consent record.==",
             "sub": "DPDP Rules: notice, consent and parental consent apply from 13 May 2027.", "chips": ["Plain notice", "Parent consent, recorded", "?Collect less"]}]))

add(dict(id="li-sat-proof", day="sat", platform="linkedin", type="post", pair=None, pillar="Proof and people",
    hook="F16 Status-Strip Humility", angle="500+ apps and 4.8 on Clutch, but the job is a reply within one business day", keyword="", lang="english", src=[],
    research="R5 (proof/people post)", hashtags=["#softwaredevelopment"],
    content="""On a proposal, Softnear is "500+ mobile app projects delivered" and "4.8 on Clutch".

On a Tuesday morning, none of that helps the founder whose app crashed overnight.

What helps is smaller and less impressive. Someone replies within one business day. The NDA was signed before anyone saw a line of code. A developer can be onboarded within 72 hours if the team needs more hands.

We've been building software since 2018, for startups, agencies and enterprises in India, the USA, the UK and Europe. The numbers on the website are a summary of a lot of those ordinary days.

We think clients rarely remember the launch. They remember how the first bad day after launch was handled.

So that's what we try to be good at.

Founders and product leads who work with an outside team: what did they do on a bad day that made you keep working with them?""",
    slides=[{"kind": "stat", "eyebrow": "Softnear since 2018", "big": "500+", "title": "mobile app projects delivered",
             "body": "4.8 on Clutch. NDA on every engagement. A reply within one business day."}]))

add(dict(id="li-sun-checkout-video", day="sun", platform="linkedin", type="reel", pair=("S9", "I8"), pillar="Offer",
    hook="#23 The Statistic (reel)", angle="3 phone-checkout fixes after Cyber Monday", keyword="CHECKOUT", lang="english", src=["adobe_mobile", "baymard"],
    research="T1, R1, R5", hashtags=["#ecommerce", "#UXdesign"], reel="reel-checkout",
    content="""57% of Cyber Monday sales last year were made on a phone (Adobe). Seven in ten carts never reach payment (Baymard).

If your store had a quieter Cyber Monday than you hoped, the checkout is the first place to look, before the ad budget.

Three fixes in this short video:
1. Guest checkout, no forced account
2. Address autocomplete, less typing on a small screen
3. The full price, delivery included, shown early

Christmas and New Year sales are still ahead, and these three are quick to put right.

Which of the three is missing on your store today?

P.S. DM us CHECKOUT for a free 20-minute call on your Shopify checkout. Link in the first comment."""))

# ======================= Instagram =======================
add(dict(id="ig-mon-reel-venue", day="mon", platform="instagram", type="reel", pair=("S8", "I6"), pillar="Buyer pain + fix",
    hook="#17 Head To Head", angle="form vs WhatsApp: first reply wins the wedding booking", keyword="VENUE", lang="hindi", src=["cait"],
    research="T4, R1", reel="reel-venue", hashtags=["#banquethall", "#weddingvenue", "#whatsappbusiness"],
    content="""Venue and hotel owners: comment VENUE and we'll set up a free 20-minute call on your WhatsApp enquiries.

CAIT expects around 52 lakh weddings in India between 21 November and 15 December. So every banquet hall booking enquiry arrives now, and they all ask the same 4 things: is 12 December free, how many guests, 20 rooms for the family, is parking included?

We build AI for wedding venues and hotels that checks your booking calendar and drafts the WhatsApp reply. Your team approves every rate, discount and date hold before it goes out.

The couple gets an answer at 11 pm. Your team keeps the site visits."""))

add(dict(id="ig-tue-reel-aisearch", day="tue", platform="instagram", type="reel", pair=("S10", "I8"), pillar="Buyer pain + fix",
    hook="#24 The Reveal", angle="AI assistants pick stores now: 3 fixes", keyword="FOUND", lang="hindi", src=["adobe_ai"],
    research="T2, R1, R4", reel="reel-aisearch", hashtags=["#shopifystore", "#aisearch", "#d2cbrand"],
    content="""Online store owners: comment FOUND for a free 20-minute call on how your store shows up on Google and in AI search.

Shoppers now ask ChatGPT where to buy. Last Cyber Monday, visits from AI assistants to US stores rose 670% (Adobe).

AI search optimization is mostly good SEO done properly: product pages that answer real questions, structured data on every product, and mentions on the sites AI already trusts.

If an assistant can't read your store, it recommends someone else's."""))

add(dict(id="ig-wed-reel-emi", day="wed", platform="instagram", type="reel", pair=("S2", "I3"), pillar="Buyer pain + fix",
    hook="#16 The Verbatim Question", angle="RBI decides 4 Dec: your loan app should answer 'will my EMI change?'", keyword="EMI", lang="hindi", src=["rbi"],
    research="T3, R1, R3", reel="reel-emi", hashtags=["#fintechindia", "#loanapp", "#nbfc"],
    content="""Lenders and fintech founders: comment EMI for a free 20-minute call on your loan app.

The RBI's policy committee meets from 2 to 4 December, and the decision is due on Friday. By Saturday morning your borrowers will be asking one thing: will my EMI change?

A good loan app answers that on the loan screen. Fixed or floating. The next EMI date and amount. What changes, and from when. Then one in-app message, sent only once your rates are updated in the loan system.

We build loan app features like this, so your support team keeps the hardship cases instead of answering the same question all weekend."""))

add(dict(id="ig-thu-carousel-dpdp", day="thu", platform="instagram", type="carousel", pair=("S1", "I2"), pillar="Buyer pain + fix (Teach)",
    hook="Job B caption · cover 'Your admission form needs consent'", angle="DPDP checklist for school and coaching websites (13 May 2027)", keyword="CONSENT", lang="english", src=["dpdp"],
    research="T5, R1 (the one carousel: a real checklist)", hashtags=["#dpdp", "#schoolmanagement", "#coachinginstitute"],
    content="""Your school's admission form needs a parent's consent by 13 May 2027.

That's when most of India's DPDP Rules 2025 apply, including rule 10: verifiable consent from a parent before you process a child's data. For a school, a coaching institute or an ed-tech app, that's almost every student under 18.

Inside is a 5-point DPDP compliance checklist for your website, fee portal and school management software, written for your next meeting with the IT team.

Ask your lawyer about the law. Ask your developer about the forms.

Comment CONSENT and we'll set up a free 20-minute call on your portal.""",
    slides=[
        {"kind": "headline", "eyebrow": "Schools & coaching institutes", "title": "Your admission form ==needs consent==", "sub": "India's DPDP Rules apply from 13 May 2027. Start with the website."},
        {"kind": "statement", "eyebrow": "Why it matters", "title": "Most of your students are ==children under the law.==", "sub": "Rule 10: verifiable consent from a parent before you process their data."},
        {"kind": "point", "eyebrow": "Check 1", "title": "A ==plain notice== on every form", "body": "What you collect, why, and who to contact. In the language parents read."},
        {"kind": "point", "eyebrow": "Check 2", "title": "Parent consent, ==recorded==", "body": "A real consent step with a date, and a way to withdraw it later."},
        {"kind": "point", "eyebrow": "Check 3", "title": "Collect ==less==", "body": "Drop the fields nobody uses. Less data, less to protect."},
        {"kind": "point", "eyebrow": "Check 4", "title": "Access ==by role==", "body": "A counsellor doesn't need fee records. A teacher doesn't need Aadhaar numbers."},
        {"kind": "list", "eyebrow": "Screenshot this", "title": "DPDP checklist for your portal", "items": [{"text": "Plain notice on every form"}, {"text": "Parent consent, recorded and withdrawable"}, {"text": "Collect less data"}, {"text": "Access by role"}, {"text": "A log of who saw what"}], "highlight": 1},
        {"kind": "cta", "eyebrow": "Web development for education", "title": "Comment ==CONSENT==", "body": "Free 20-minute call on your school website, portal or parent app.", "button": "Comment CONSENT"},
    ]))

add(dict(id="ig-fri-reel-checkout", day="fri", platform="instagram", type="reel", pair=("S9", "I8"), pillar="Offer",
    hook="#23 The Statistic", angle="57% of Cyber Monday sales on a phone: 3 checkout fixes", keyword="CHECKOUT", lang="hindi", src=["adobe_mobile", "baymard"],
    research="T1, R1", reel="reel-checkout", hashtags=["#shopifystore", "#checkout", "#d2cbrand"],
    content="""Shopify and D2C store owners: comment CHECKOUT for a free 20-minute call on your checkout.

Adobe counted 57% of US Cyber Monday 2025 sales on phones. Baymard puts cart abandonment at about 70%, across 50 studies.

So before your Christmas and New Year sale, we'd fix the Shopify checkout page first. Turn on guest checkout. Add address autocomplete. Show delivery and the full price before you ask for payment, because surprise costs are the top reason people quit.

Then test it yourself. You'll want a ₹10,000 Android phone, mobile data and one thumb."""))

add(dict(id="ig-sat-dpdp-offer", day="sat", platform="instagram", type="post", pair=("S1", "I2"), pillar="Offer",
    hook="Job B caption · single image", angle="13 May 2027: is your school portal ready for parent consent?", keyword="CONSENT", lang="english", src=["dpdp"],
    research="T5, R1 (replaces a venue single to respect R5)", hashtags=["#dpdp", "#schoolmanagement", "#coachinginstitute"],
    content="""13 May 2027 is the date to put in your school calendar.

That's when most of India's DPDP Rules apply, including a parent's verifiable consent before a school, coaching centre or ed-tech app processes a child's data.

Your admission form, school portal and parent app all collect that data. We build and fix school websites and portals so each one shows a clear notice, saves the consent with a date, and asks for less.

Comment CONSENT for a free 20-minute call and a cost and timeline estimate.""",
    slides=[{"kind": "headline", "eyebrow": "Schools & coaching institutes", "title": "13 May 2027. ==Is your portal ready?==",
             "sub": "DPDP Rules: a parent's consent before you process a child's data.", "chips": ["Admission form", "Fee portal", "?Parent app"]}]))

add(dict(id="ig-sun-proof", day="sun", platform="instagram", type="post", pair=None, pillar="Proof and people",
    hook="Job B caption · stat card", angle="since 2018: 500+ apps, 4.8 Clutch, 72-hour onboarding; ask what to cover next", keyword="", lang="english", src=[],
    research="R1 (proof post; replaces an AI-search single to respect R5)", hashtags=["#softwaredevelopment", "#appdevelopment", "#startupindia"],
    content="""Since 2018 we've built software for startups, agencies and enterprises in India, the USA, the UK and Europe.

500+ mobile app projects. A 4.8 rating on Clutch. An NDA signed before anyone sees your code, a reply within one business day, and a dedicated developer onboarded within 72 hours when you need one.

This week we posted about Cyber Monday checkouts, loan apps before the RBI decision, wedding-venue WhatsApp replies, AI search and DPDP for schools.

Which one should we go deeper on next week? Tell us in the comments.""",
    slides=[{"kind": "stat", "eyebrow": "Softnear since 2018", "big": "72 hrs", "title": "to onboard a dedicated developer",
             "body": "500+ mobile app projects. 4.8 on Clutch. NDA on every engagement."}]))

# ======================= Facebook =======================
add(dict(id="fb-tue-emi", day="tue", platform="facebook", type="post", pair=("S2", "I3"), pillar="Buyer pain + fix",
    hook="repurposed (plain language)", angle="RBI meets this week; borrowers will ask 'will my EMI change?'", keyword="EMI", lang="english", src=["rbi"],
    research="T3, R8", hashtags=["#loanapp", "#fintech"],
    content="""If you run a loan business, an NBFC or a small finance company, this week will end with one question from your customers: "Will my EMI change?"

The RBI's policy meeting runs from 2 to 4 December. On Friday evening, people will read the news and open your app or call your office.

Your app can answer before they call. Show them on the loan screen whether their rate is fixed or floating, the next EMI date and amount, and what changes, if anything. Then send one message once your rates are updated.

We build loan apps that work like this. Comment EMI and we'll set up a free 20-minute call.

What does your app show a borrower today?""",
    slides=[{"kind": "headline", "eyebrow": "Loan businesses & NBFCs", "title": "\"Will my EMI change?\" ==Answer it in the app.==",
             "sub": "RBI decides on 4 December. Show the answer before they call.", "chips": ["Fixed or floating", "Next EMI", "?What changes"]}]))

add(dict(id="fb-wed-dpdp", day="wed", platform="facebook", type="post", pair=("S1", "I2"), pillar="Buyer pain + fix",
    hook="repurposed (plain language)", angle="school/coaching website forms need parent consent by 13 May 2027", keyword="CONSENT", lang="english", src=["dpdp"],
    research="T5, R8", hashtags=["#school", "#coaching", "#DPDP"],
    content="""Do you run a school, a coaching centre or a tuition class with an online admission or enquiry form?

From 13 May 2027, India's data protection rules (DPDP) ask for a clear notice on that form and, for students under 18, a parent's consent before you use their details.

It's easier to fix now than in April. Usually it means a short notice on each form, a consent tick that is saved with the date, fewer fields, and making sure only the right staff can see student records.

We build and fix school websites and portals. Comment CONSENT and we'll set up a free 20-minute call.

How many places does your school keep student details today?""",
    slides=[{"kind": "headline", "eyebrow": "Schools & coaching centres", "title": "Your enquiry form needs ==a parent's consent.==",
             "sub": "India's DPDP Rules apply from 13 May 2027. Fix the form now, not in April.", "chips": ["Short notice", "Consent saved", "?Fewer fields"]}]))

add(dict(id="fb-thu-reel-checkout", day="thu", platform="facebook", type="reel", pair=("S9", "I8"), pillar="Buyer pain + fix",
    hook="#23 The Statistic (reel)", angle="phone checkout fixes before Christmas sales", keyword="CHECKOUT", lang="hindi", src=["adobe_mobile", "baymard"],
    research="T1, R1, R8", reel="reel-checkout", hashtags=["#onlinebusiness", "#shopify"],
    content="""Sell online? Most of your customers pay on a phone.

On Cyber Monday 2025, 57% of US online sales were made on mobile (Adobe). About 7 in 10 people who add something to the cart leave without paying, according to Baymard's research across 50 studies.

Three quick fixes before your Christmas sale. Let people check out as a guest. Autocomplete the address. Show the full price with delivery before the payment page.

Comment CHECKOUT and we'll set up a free 20-minute call on your store's checkout."""))

add(dict(id="fb-fri-reel-venue", day="fri", platform="facebook", type="reel", pair=("S8", "I6"), pillar="Offer",
    hook="#17 Head To Head (reel)", angle="venues: first WhatsApp reply wins the wedding", keyword="VENUE", lang="hindi", src=["cait"],
    research="T4, R1, R8", reel="reel-venue", hashtags=["#weddingseason", "#banquethall"],
    content="""Banquet hall, marriage garden or hotel owner? Look at your WhatsApp tonight.

In wedding season a family messages 4 or 5 venues at once, often at 10 or 11 pm, and the one that replies first usually gets the site visit. CAIT expects about 52 lakh weddings in India before 15 December.

We set up AI that checks your booking calendar and drafts the reply. Your team reads it and sends it. Rates, discounts and date holds stay with your team, always.

Comment VENUE and we'll set up a free 20-minute call."""))

add(dict(id="fb-sat-reel-aisearch", day="sat", platform="facebook", type="reel", pair=("S10", "I8"), pillar="Buyer pain + fix",
    hook="#24 The Reveal (reel)", angle="ChatGPT recommends stores now; make yours readable", keyword="FOUND", lang="hindi", src=["adobe_ai"],
    research="T2, R1, R8", reel="reel-aisearch", hashtags=["#onlinestore", "#SEO"],
    content="""Your customers don't only search on Google any more.

Many now ask ChatGPT where to buy. Adobe saw visits from AI assistants to US online stores jump 670% on Cyber Monday 2025, and Indian shoppers use the very same apps every day.

If you sell online, make your store easy for AI to read: product pages that answer real questions like size, delivery time and returns, product details set up properly behind the scenes, and genuine reviews on other sites.

Comment FOUND. We'll set up a free 20-minute call on how your store shows up on Google and in AI search."""))

add(dict(id="fb-sun-emi-offer", day="sun", platform="facebook", type="post", pair=("S2", "I3"), pillar="Offer",
    hook="repurposed (follow-up after the decision)", angle="after the RBI decision: did your app answer, or did your phone ring?", keyword="EMI", lang="english", src=["rbi"],
    research="T3, R3, R8", hashtags=["#loanapp", "#NBFC"],
    content="""The RBI's policy decision was due on Friday, 4 December. For lenders, the real test was this weekend.

Did your customers find their answer in your app? Or did they call?

If it was the phone, you've got until the next policy meeting on 3 to 5 February to fix it. A loan screen that says fixed or floating, the next EMI and exactly what changed, followed by one clear message to every affected borrower, takes most of those Saturday calls away.

We build loan apps for NBFCs and finance companies. Comment EMI for a free 20-minute call and a cost and timeline estimate.""",
    slides=[{"kind": "headline", "eyebrow": "Lenders & NBFCs", "title": "Did your app answer, ==or did your phone ring?==",
             "sub": "Get the loan screen ready before the next RBI meeting in February.", "chips": ["Fixed or floating", "Next EMI", "?One clear message"]}]))

# ======================= Threads =======================
add(dict(id="th-mon-emi", day="mon", platform="threads", type="post", pair=("S2", "I3"), pillar="Opinion",
    hook="question to founders", angle="RBI meets this week: what will your loan app show?", keyword="", lang="english", src=["rbi"],
    research="T3, R7", hashtags=["#fintech"],
    content="""RBI's policy meeting runs 2 to 4 December.

Fintech founders: at 9 pm on Friday a borrower reads the headline, opens your app and wants one answer. Will my EMI change?

What does your loan screen show them? A balance and a "Pay now" button, or the answer?"""))

add(dict(id="th-tue-dpdp", day="tue", platform="threads", type="post", pair=("S1", "I2"), pillar="Opinion",
    hook="opinion", angle="DPDP: the WhatsApp group is the data map nobody drew", keyword="", lang="english", src=["dpdp"],
    research="T5, R7", hashtags=["#DPDP"],
    content="""Schools are getting ready for India's DPDP Rules (most apply from 13 May 2027) by fixing the admission form.

I'd say the form is the easy part. Your student data also sits in the fee portal, the parent app, a class WhatsApp group with 60 parents, and the Excel sheet your counsellor exports at 6 pm.

School and coaching owners, which one worries you most?"""))

add(dict(id="th-wed-checkout", day="wed", platform="threads", type="post", pair=("S9", "I8"), pillar="Buyer pain + fix",
    hook="tip", angle="test your checkout on a cheap Android on mobile data", keyword="", lang="english", src=["adobe_mobile"],
    research="T1, R7", hashtags=["#ecommerce"],
    content="""Cheapest checkout test there is: buy from your own store on a ₹10,000 Android phone, on mobile data, with one thumb.

Write down every moment you hesitate. That list is your checkout roadmap.

57% of last Cyber Monday's US sales were on phones (Adobe). Did yours feel like it was built for one?""",
    slides=[{"kind": "statement", "eyebrow": "The 10-minute checkout test", "title": "Buy from your own store ==on a cheap phone.==",
             "sub": "Mobile data. One thumb. Write down every pause."}]))

add(dict(id="th-thu-venue", day="thu", platform="threads", type="post", pair=("S8", "I6"), pillar="Opinion",
    hook="behind-the-scenes question", angle="wedding venues: which enquiry do you answer most?", keyword="VENUE", lang="english", src=["cait"],
    research="T4, R7", hashtags=["#weddingseason"],
    content="""Wedding venue owners, quick one.

Which WhatsApp message does your team type most in December? I'd bet it's the date check, sent late at night by a family that has just finished dinner and is comparing 5 halls at once for a 14 December wedding. Or is it the 20 rooms?

We build AI that drafts those replies. You approve the rates. DM us VENUE.""",
    slides=[{"kind": "list", "eyebrow": "Wedding season on WhatsApp", "title": "Which one does your team ==type most?==",
             "items": [{"text": "\"Is 12 December free?\""}, {"text": "\"How many guests does the lawn take?\""}, {"text": "\"Do you have 20 rooms?\""}, {"text": "\"Is parking included?\""}], "highlight": 0}]))

add(dict(id="th-fri-aisearch", day="fri", platform="threads", type="post", pair=("S10", "I8"), pillar="Opinion",
    hook="opinion", angle="AI search optimization is just SEO without shortcuts", keyword="FOUND", lang="english", src=["adobe_ai"],
    research="T2, R7", hashtags=["#SEO"],
    content="""Hot take: "AI search optimization" is just SEO without the shortcuts.

Pages that answer real questions. Structured data on every product. Mentions on sites people already trust. Stores that skipped those for five years are the ones ChatGPT and Gemini now can't recommend, and Adobe saw AI-assistant visits to US stores up 670% last Cyber Monday.

Store owners, have you asked ChatGPT about your own products yet? DM us FOUND if the answer surprised you."""))

add(dict(id="th-sat-bts", day="sat", platform="threads", type="post", pair=None, pillar="Proof and people",
    hook="behind-the-scenes", angle="the first question we ask before quoting", keyword="", lang="english", src=[],
    research="R7 (conversation, no service)", hashtags=["#softwaredevelopment"],
    content="""Before we quote on any software project, we ask one question. What does "done" look like?

We don't mean the 40-item feature list from the brief, which nearly always grows. We mean the exact moment on launch day, say 10 am on a Monday, when the client opens the app and says "yes, this works".

Founders, what's yours?"""))

add(dict(id="th-sun-question", day="sun", platform="threads", type="post", pair=None, pillar="Opinion",
    hook="question to founders", angle="what you'd cut from version one", keyword="", lang="english", src=[],
    research="R7 (conversation, no service)", hashtags=["#startups"],
    content="""Founders: if you had to launch in 6 weeks instead of 6 months, what's the first feature you'd cut?

We ask that on almost every new project, usually in the first 20-minute call and long before anyone has opened a spec, drawn a screen or argued about the stack.

Tell us yours in one line. We'll reply to every answer this week, and we'll tell you what we'd cut too."""))

# ======================= LinkedIn personal (linkedin_personal) =======================
add(dict(id="lp-mon-scope", day="mon", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="A8 Evasive-Sentence Test + F15 Explain-to-Kids", angle="'It should be simple' is the most expensive sentence in a software project", keyword="", lang="english", src=[],
    research="Section 5, R6 (brand position 1)", hashtags=["#softwaredevelopment"],
    content="""The most expensive sentence I hear on a new software project is "it should be simple".

It's always said kindly. Nobody means harm by it. And it skips the one thing that decides the budget: what "done" looks like.

I've been building software since 2018, for startups, agencies and enterprises in India, the USA, the UK and Europe. I'm convinced most projects that go over don't fail on bad code. They fail because two people agreed on a sentence that meant different things to each of them.

"Users can log in." With what? Email, phone OTP, Google? What happens on the fifth wrong password? Who resets it?

"Simple" hides about twenty decisions like that. Each one is cheap to make in a meeting and expensive to discover in week six.

So I now treat "it should be simple" the way a doctor treats "it's probably nothing". Not as a reason to relax. As a reason to ask a few more questions.

Three that do most of the work:
1. Who is the first user, by name or by job title?
2. What is the one thing they must be able to do on day one?
3. How will we both know it's finished?

If we can't answer the third one together, we're not ready to estimate yet.

What's the sentence on your projects that sounds harmless and costs the most?""",
    slides=[{"kind": "statement", "eyebrow": "A note from our co-founder", "title": "\"It should be simple\" ==is the most expensive sentence== in software.",
             "sub": "It hides twenty decisions nobody has made yet."}]))

add(dict(id="lp-tue-small-v1", day="tue", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="A5 Unglamorous Bet + F10 Contrarian", angle="version one should be smaller than the client wants", keyword="", lang="english", src=[],
    research="Section 5, R6 (brand position 2)", hashtags=["#startups", "#MVP"],
    content="""I tell almost every founder the same unpopular thing in the first call: version one should be smaller than you want it to be.

It's not what anyone wants to hear from the team they're about to pay. A smaller first version sounds like a smaller project.

But the products that grow are rarely the ones that launched everything at once. They're usually the ones that shipped the one flow that mattered, watched real people use it, and paid for the second version with what they learned from the first.

The big launch has a hidden cost. Every feature in it is a guess, and every guess has to be built, tested and maintained before a single user has said whether they want it.

What I ask instead:
- Which single action, if it works, proves the product is worth more money?
- What can be done by a person, by hand, for the first 50 users?
- What would you be embarrassed not to have, versus what would just be nice?

The answer to the first question is version one. The rest is a list for later.

Founders who launched small: what did you cut that you never ended up building at all?"""))

add(dict(id="lp-wed-ai-juniors", day="wed", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="A6 Limit of Delegation + F18 False-Binary Dissolve", angle="code got cheap; knowing what to build didn't", keyword="", lang="english", src=["vembu"],
    research="Section 5, R6 (founder debate this month; brand position 3)", hashtags=["#AI", "#softwareengineering"],
    content="""This month I've seen two answers to "what do AI coding agents mean for software teams?", and I don't think either is right.

Answer one: AI writes the code now, so you need far fewer engineers. Sridhar Vembu said publicly in October that AI could soon out-code most programmers, and plenty of founders took that as a hiring plan.

Answer two: nothing changes, AI is autocomplete with good marketing.

Both miss where the cost of software actually sits.

Writing code has become cheaper. But writing code was never the expensive part of a project. The expensive part was deciding what to build, finding out what the client actually meant, and fixing the thing that worked in the demo and broke in production.

None of that got cheaper. Some of it got harder, because a team can now produce a lot of plausible code very quickly, and somebody still has to read it, question it and own it.

So the people I value more this year are the ones who can say "this is the wrong feature" before anyone writes it, and the ones who review generated code like it was written by a confident stranger.

AI belongs where a task repeats. Judgement doesn't repeat, so it stays with people.

If you lead an engineering team: what has AI made cheaper for you, and what has it made more expensive?"""))

add(dict(id="lp-thu-trial", day="thu", platform="linkedin_personal", type="post", pair=("S13", "I5"), pillar="Building in public",
    hook="A4 Scarce-Shots Math + F7 Odd-Precision (no money)", angle="5 days of real commits beat a CV and three interviews", keyword="TRIAL", lang="english", src=[],
    research="Section 5, R6 (brand position 4; P.S. service mention 1 of 2)", hashtags=["#hiring", "#startups"],
    content="""A CV, a take-home test and three interviews tell you less about a developer than five days of real commits.

The interview loop measures how well someone interviews. A week in your codebase measures how they work: whether they ask before they build, how small their first pull request is, what they say in standup when they're stuck.

That's why I believe in trial weeks over long hiring loops, especially for a startup that is one engineer short and losing a sprint every week the seat stays empty.

The way I'd run one:
- Day 1: a real ticket from the backlog, not a puzzle
- Day 3: read the first pull request together
- Day 5: ask the rest of the team one question, "do you want to keep working with this person?"

If the answer is no, you've lost a week. If you hire wrong after a six-week loop, you've lost a quarter.

Founders and CTOs: what's the earliest signal that told you a hire was going to work out?

P.S. At Softnear we offer exactly this: dedicated React, Node.js and Python developers, onboarded within 72 hours, with a 7-day risk-free trial. Link in the first comment.""",
    slides=[{"kind": "statement", "eyebrow": "A note from our co-founder", "title": "Five days of real commits ==beat three interviews.==",
             "sub": "A real ticket on day 1. The first pull request by day 3."}]))

add(dict(id="lp-fri-india-global", day="fri", platform="linkedin_personal", type="post", pair=None, pillar="Proof",
    hook="A1 Reprice the Category + F1 Anaphora", angle="what wins trust when an Indian team builds for US/UK clients is boring process", keyword="", lang="english", src=[],
    research="Section 5, R6 (founder-stories facts only)", hashtags=["#outsourcing"],
    content="""When a founder in the USA or the UK first talks to an Indian development team, every question they ask is really one question. Can I trust people I've never met, eight or ten hours away?

We've been answering that question since 2018. The honest answer is that trust isn't won in the pitch. It's won by small, boring promises that are kept every single time.

An NDA signed before anyone sees a line of your code.

A reply within one business day, even when the reply is "we don't know yet, here's when we will".

A developer onboarded within 72 hours when you say you need one, not "early next month".

A written definition of done before the estimate, so nobody argues about scope in week six.

None of these would make a good slide. But they're what trust is actually made of.

The label "offshore" makes buyers think about price. The ones who stay with an Indian team for years are thinking about something else: whether the team did what it said, on the days it said.

If you've hired a remote team in another country: what was the first thing that made you trust them, or stop trusting them?"""))

add(dict(id="lp-sat-whitelabel", day="sat", platform="linkedin_personal", type="post", pair=("S13", "I5"), pillar="Conviction",
    hook="A9 Delegation Line + F17 Controlled A/B (thought experiment)", angle="agencies should never have to explain who wrote the code", keyword="", lang="english", src=[],
    research="Section 5, R6 (brand position 5; P.S. service mention 2 of 2)", hashtags=["#agencies", "#whitelabel"],
    content="""Picture two agencies building the same app for the same client, with the same outside development partner.

Agency A gets asked in month three, "who actually wrote this?" and has to explain, apologise and rebuild some trust.

Agency B never gets asked, because the code, the commits, the documentation and the handover all look like the agency's own work. The partner joins standups under the agency's name and talks to the client the way the agency would.

The code could be identical. The client relationship isn't.

I've believed for a long time that an agency should never have to explain to its client who wrote the code. Not because anything is being hidden. The agency owns the relationship, the quality and the result, so the work should feel like theirs from the first commit to the last.

That shapes how a white-label team has to behave: your naming conventions, your tools, your tone with the client, an NDA before anything starts, and a handover that leaves nothing that needs explaining.

Agency owners: what's the one thing an outside dev team did that made your client notice them?

P.S. We work this way for agencies at Softnear: white-label development, QA and SEO under your name. Link in the first comment."""))

add(dict(id="lp-sun-needs-story", day="sun", platform="linkedin_personal", type="post", pair=None, pillar="Building in public",
    hook="F4 Time-Anchor Confession (needs a real story)", angle="a project that went wrong and what we changed afterwards", keyword="", lang="english", src=[], needs_story=True,
    research="Section 5, R6 (founder-stories.md 'Stories wanted')", hashtags=["#founders"],
    content="""In {{story: year}}, we lost {{story: what was lost: a client, a deadline, a month of work}} on a project I still think about.

{{story: two or three lines on what happened, with no client name. What did the client expect, what did we deliver, when did you realise it had gone wrong?}}

The code wasn't the problem. {{story: what the real cause was, in one sentence. e.g. we estimated before agreeing what done looked like}}

What we changed afterwards:

{{story: the one rule you introduced because of it, and that you still follow today}}

I don't tell this story because it's comfortable. I tell it because almost every rule we work by now came from a week like that one.

Founders: which rule in your company exists because of one bad project?"""))

# ---------------------------------------------------------------- outputs
PLAT_SHORT = {"linkedin": "LI", "linkedin_personal": "LI personal", "instagram": "IG", "facebook": "FB", "threads": "Threads"}


def title(p):
    pair = f"{p['pair'][0]}x{p['pair'][1]}" if p["pair"] else "No service"
    if p["platform"] == "linkedin_personal" and p["pair"] is None:
        pair = "Founder (no service)"
    kw = p["keyword"] or "none"
    lang = "Hindi" if p["lang"] == "hindi" else "English"
    t = f"{W} – {pair} – {p['pillar']} – {p['angle']} – keyword {kw} – {lang}"
    if p.get("reel") and p["platform"] in ("instagram", "facebook"):
        t += " (Hindi VO pending, music cut attached)"
    elif p.get("reel"):
        t += " (English VO pending, music cut attached)"
    if p["src"]:
        t += " – CHECK: " + ", ".join(sorted({{"adobe_mobile": "Adobe 57% mobile", "adobe_ai": "Adobe AI traffic +670%", "baymard": "Baymard 70%",
                                                 "rbi": "RBI MPC 2-4 Dec", "cait": "CAIT 52 lakh weddings", "dpdp": "DPDP 13 May 2027",
                                                 "vembu": "Vembu quote"}[s] for s in p["src"]}))
    if p.get("needs_story"):
        t = "NEEDS STORY – " + t
    return t[:200]


def main():
    week = {"handle": "@official_softnear", "posts": []}
    for name, r in REELS.items():
        week["posts"].append({"id": name, "platform": "instagram", "format": "reel", "seconds_per_slide": 3.2,
                              "music": r["music"], "slides": [f[0] for f in r["frames"]]})
    for p in P:
        if "slides" in p:
            fmt = "carousel" if len(p["slides"]) > 1 else "image"
            plat = {"linkedin_personal": "linkedin", "threads": "instagram"}.get(p["platform"], p["platform"])
            week["posts"].append({"id": p["id"], "platform": plat, "format": fmt, "slides": p["slides"]})
    (HERE.parent / "week.json").write_text(json.dumps(week, ensure_ascii=False, indent=1))

    out = []
    for p in P:
        (HERE / f"{p['id']}.txt").write_text(p["content"] + ("\n\n" + " ".join(p["hashtags"]) if p["hashtags"] else "") + "\n")
        dt = DAYS[p["day"]]
        wk = p["day"] in ("sat", "sun")
        when = f"{dt} {TIME[p['platform']][1 if wk else 0]}"
        if p.get("reel"):
            media = [f"{RAW}/{p['reel']}/reel.mp4"]
        else:
            n = len(p.get("slides", []))
            media = [f"{RAW}/{p['id']}/slide-{i:02d}.png" for i in range(1, n + 1)]
        brief = [f"Research: {p['research']} (see {FOLDER}/research.md). Formula/hook: {p['hook']}."]
        if p.get("reel"):
            r = REELS[p["reel"]]
            brief.append(f"REEL {p['reel']} · hook {r['hook']} scored {r['hook_score']} (hookscore.py) · 6 frames, 1080x1920, English on-screen text · music: original '{r['music']}' bed from _system/music.py.")
            brief.append("VOICEOVER NOT BUILT: Bloom balance 0.21 credits on 27 Nov, and the cloud run cannot download Bloom files. Attached = music-only cut. Build the voiced version with _system/build_vo.py (see script.md in the reel folder) and swap the media before approving.")
            vo = "hi" if p["platform"] in ("instagram", "facebook") else "en"
            for i, (s, en, hi) in enumerate(r["frames"], 1):
                on = (s.get("title", "") + " / " + s.get("sub", s.get("body", ""))).replace("==", "")
                brief.append(f"Frame {i}: on screen \"{on}\" · VO ({vo}): {hi if vo == 'hi' else en}")
        elif p.get("slides"):
            for i, s in enumerate(p["slides"], 1):
                txt = " / ".join(str(s.get(k)) for k in ("eyebrow", "big", "title", "sub", "body") if s.get(k)).replace("==", "").replace("**", "")
                if s.get("items"):
                    txt += " / " + "; ".join(it["text"] for it in s["items"])
                if s.get("chips"):
                    txt += " / chips: " + ", ".join(c.lstrip("?") for c in s["chips"])
                brief.append(f"Slide {i}: {txt}")
            brief.append("Alt text: " + p["slides"][0].get("title", "").replace("==", "").replace("**", "") + " (Softnear brand card, blue and yellow on white).")
        else:
            brief.append("Text-only post.")
        for s in p["src"]:
            brief.append("Source (CHECK): " + SRC[s])
        if p.get("needs_story"):
            brief.append("NEEDS STORY: the co-founder must fill every {{story: ...}} with a real event (no client names), or reject this post. Do not publish with placeholders.")
        first_comment, link = "", ""
        if p["platform"] in ("linkedin", "linkedin_personal") and p["pair"]:
            first_comment = f"More on how we work: {utm(p['platform'], *p['pair'])}"
        if p["platform"] == "facebook" and p["pair"]:
            link = utm("facebook", *p["pair"])
        ptype = {"post": "post", "carousel": "carousel", "reel": "reel"}[p["type"]]
        if p["platform"] == "linkedin" and p["type"] == "carousel":
            ptype = "carousel"
        out.append({
            "campaign": CAMPAIGN, "platform": p["platform"], "scheduled_at": when, "title": title(p),
            "service": p["pair"][0] if p["pair"] else "", "industry": p["pair"][1] if p["pair"] else "",
            "pillar": p["pillar"], "hook": p["hook"], "lead_keyword": p["keyword"], "language": p["lang"],
            "content": p["content"], "hashtags": p["hashtags"], "first_comment": first_comment, "link_url": link,
            "media_urls": media, "post_type": ptype, "media_brief": "\n".join(brief), "_id": p["id"],
        })
    (HERE.parent / "postdesk.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    # reel scripts
    for name, r in REELS.items():
        d = HERE.parent / name
        d.mkdir(exist_ok=True)
        lines = [f"# Reel {name} ({r['pair'][0]}x{r['pair'][1]})", "",
                 f"Hook {r['hook']} scored {r['hook_score']} · keyword `{r['keyword']}` · 6 frames 1080x1920 · music `{r['music']}` (original, `_system/music.py`)", "",
                 "| frame | on screen (English) | English voiceover | Hindi voiceover |", "| --- | --- | --- | --- |"]
        for i, (s, en, hi) in enumerate(r["frames"], 1):
            on = (s.get("big", "") + " " + s.get("title", "") + " / " + s.get("sub", s.get("body", ""))).strip().replace("==", "**")
            lines.append(f"| {i} | {on} | {en} | {hi} |")
        lines += ["", "## Files", "", "- `reel.mp4`: music-only cut (render.py, 3.2 s per frame). **Not final**: every reel needs a voiceover.",
                  "- Voiceover not generated this run: Bloom balance was 0.21 credits on 2026-11-27, and the cloud run cannot download Bloom audio.", "",
                  "## Build the voiced versions (team, ~5 minutes)", "", "```bash",
                  "# 1. Generate one clip per frame (ElevenLabs v4 'christopher' via Bloom, brand Softnear), from the table above.",
                  f"#    Save as {FOLDER}/{name}/vo/hi/01.mp3 .. 06.mp3 and vo/en/01.mp3 .. 06.mp3",
                  f"python3 _system/build_vo.py {FOLDER}/{name} {FOLDER}/{name}/vo/hi {FOLDER}/{name}/reel-hi.mp4 --style {r['music']}",
                  f"python3 _system/build_vo.py {FOLDER}/{name} {FOLDER}/{name}/vo/en {FOLDER}/{name}/reel-en.mp4 --style {r['music']}",
                  "```", "", "Instagram and Facebook get `reel-hi.mp4`; LinkedIn gets `reel-en.mp4`. Replace the media on the PostDesk posts before approving."]
        (d / "script.md").write_text("\n".join(lines) + "\n")
        (d / "vo-en.txt").write_text("\n".join(f[1] for f in r["frames"]) + "\n")
        (d / "vo-hi.txt").write_text("\n".join(f[2] for f in r["frames"]) + "\n")
    print(len(out), "posts")


if __name__ == "__main__":
    main()
