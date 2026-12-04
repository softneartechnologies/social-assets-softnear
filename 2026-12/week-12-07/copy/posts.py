#!/usr/bin/env python3
"""Single source for the week of 2026-12-07 (W50): copy, slides and PostDesk fields.

    python3 posts.py            # writes ../week.json, copy/*.txt and ../postdesk.json
"""
import json
from pathlib import Path

WEEK = "2026-12-07"
W = "W50"
CAMPAIGN = f"Week of {WEEK}"
HERE = Path(__file__).resolve().parent
FOLDER = "2026-12/week-12-07"
RAW = f"https://raw.githubusercontent.com/softneartechnologies/social-assets-softnear/main/{FOLDER}"
DAYS = {"mon": "2026-12-07", "tue": "2026-12-08", "wed": "2026-12-09", "thu": "2026-12-10",
        "fri": "2026-12-11", "sat": "2026-12-12", "sun": "2026-12-13"}
TIME = {"linkedin": ("13:30", "10:30"), "linkedin_personal": ("18:30", "18:30"), "instagram": ("19:30", "19:30"),
        "facebook": ("18:30", "11:00"), "threads": ("12:30", "12:30")}
PAGES = {"S1": "/services/web-development", "S2": "/services/mobile-app-development", "S8": "/services/ai-development",
         "S9": "/services/ui-ux-design", "S10": "/digital-marketing/white-label-seo", "S13": "/hire"}
VO_NOTE = ("VOICEOVER NOT BUILT: Bloom balance 0.21 credits on 4 Dec 2026, and the cloud run has no other TTS "
           "(ElevenLabs/Bing/HuggingFace blocked by the network allowlist). Attached = music cut (original bed, no copyright risk). "
           "Build the voiced version with _system/build_vo.py (see script.md in the reel folder) and swap the media before approving.")


def utm(platform, s, i):
    src = {"linkedin_personal": "linkedin"}.get(platform, platform)
    return f"https://softnear.com{PAGES.get(s, '/services')}?utm_source={src}&utm_medium=social&utm_campaign={WEEK}-{s}-{i}"


# ---------------------------------------------------------------- sources (CHECK facts)
SRC = {
    "google_dec": "Google Search Status Dashboard, 24 Nov 2026: December 2026 core update 'scheduled to be released in December 2026', focused on understanding longer, multi-part questions and personalised results. Via https://rankmath.com/google-update/december-2026-core-update/ and https://searchengineland.com/google-preannounced-the-december-2026-core-update-but-it-is-not-live-or-active-yet-502947",
    "ewb": "GSTN advisory, 4 Nov 2026: e-way bill number 12 -> 14 digits and consolidated e-way bill 10 -> 11 digits from 1 Jan 2027; sandbox 'shortly'. Via https://taxguru.in/goods-and-service-tax/bill-consolidated-bill-numbering-formats-change-1-january-2027.html and https://sovos.com/in/blog/top-gst-news-november-2026/",
    "ship": "2026 holiday shipping deadlines: USPS Ground Advantage 17 Dec, Priority Mail 18 Dec, FedEx Ground 17 Dec (5-day). Via https://nbcwashington.com/news/national-international/2026-holiday-shipping-deadlines-usps-fedex-ups/4190282 ; 'where is my order' = 1,900 Google US searches/month, trend +260 (Keyword Tool, 4 Dec 2026)",
    "scapia": "Scapia data (via Kalkine, 10 Oct 2026): Christmas and New Year's Eve room rates running nearly 40% above regular dates (forecast); festive booking lead time up from ~20 to 29 days. https://www.kalkine.co.in/article/travel/indias-festive-travel-boom-drives-hotel-bookings-and-premium-stay-demand",
    "cbse": "CBSE 2027 date sheet released 6 Nov 2026; theory exams from 16 Feb 2027; practicals for regular schools from 1 Jan 2027. Via https://newsonair.gov.in/cbse-releases-2027-board-exam-date-sheet-exams-begin-16th-february/ and https://www.careerindia.com/news/cbse-board-exam-2027-date-sheet-class-10-12-schedule-011-68523.html",
    "aws": "AWS re:Invent, 1 Dec 2026: AWS Greenlight (preview) lets teams write agent rules in plain language and enforces them outside the agent; AWS IAM for agents gives each agent its own identity. Via https://arrow-ai.us/blog/ai-news-december-2026/ (vendor announcements)",
}
CHECK_LABEL = {"google_dec": "Google Dec core update", "ewb": "GSTN 14-digit EWB 1 Jan 2027", "ship": "USPS/FedEx 17 Dec + WISMO 1,900/mo",
               "scapia": "Scapia ~40% NY rates", "cbse": "CBSE 16 Feb / 1 Jan dates", "aws": "AWS Greenlight"}

# ---------------------------------------------------------------- reels (shared by IG / FB / LI)
REELS = {
    "reel-clinic": dict(pair=("S10", "I7"), music="uplift", hook="#19 The Deadline", hook_score="62.4 OK", keyword="CLINIC", src=["google_dec"], frames=[
        ({"kind": "statement", "eyebrow": "Clinics & hospitals", "title": "Google updates in December. ==Is your clinic page ready?==", "sub": "Patients ask whole questions now."},
         "Google updates in December. Your clinic page must answer whole questions before then.",
         "गूगल दिसंबर में अपडेट हो रहा है। उससे पहले आपके क्लिनिक का पेज पूरे सवालों का जवाब दे।"),
        ({"kind": "statement", "eyebrow": "How patients search", "title": "Not \"dentist\". ==\"Dentist open Sunday near me?\"==", "sub": "Google: this update is about longer questions."},
         "Patients don't type dentist anymore. They ask, which dentist near me is open on Sunday? Google says this update is about exactly these longer questions.",
         "पेशेंट अब सिर्फ़ डेंटिस्ट नहीं लिखते। वो पूछते हैं, संडे को पास में कौन सा डेंटिस्ट खुला है? गूगल के मुताबिक़ ये अपडेट ऐसे ही लंबे सवालों के बारे में है।"),
        ({"kind": "statement", "eyebrow": "Fix 1", "title": "One page ==per treatment.==", "sub": "What it is, who does it, how long it takes."},
         "Fix one: one page per treatment. What it is, which doctor does it, how long it takes.",
         "पहला: हर ट्रीटमेंट का अलग पेज। क्या है, कौन सा डॉक्टर करता है, कितना टाइम लगता है।"),
        ({"kind": "statement", "eyebrow": "Fix 2", "title": "Same timings, address, ==doctors. Everywhere.==", "sub": "Website and Google profile match."},
         "Fix two: the same timings, address and doctors on your website and your Google profile.",
         "दूसरा: टाइमिंग, एड्रेस और डॉक्टर की जानकारी, वेबसाइट और गूगल प्रोफ़ाइल पर एक जैसी।"),
        ({"kind": "statement", "eyebrow": "Fix 3", "title": "Answer what patients ==ask at reception.==", "sub": "Insurance, parking, Sunday hours."},
         "Fix three: answer the questions patients ask at your front desk. Insurance, parking, Sunday hours.",
         "तीसरा: जो सवाल पेशेंट रिसेप्शन पर पूछते हैं, उनका जवाब पेज पर। इंश्योरेंस, पार्किंग, संडे टाइमिंग।"),
        ({"kind": "cta", "eyebrow": "SEO for clinics", "title": "Comment ==CLINIC==", "body": "Free 20-minute call on your clinic's Google search.", "button": "Comment CLINIC"},
         "Comment CLINIC. At Softnear, we make clinics easy to find for the questions patients really ask.",
         "कमेंट करो CLINIC। Softnear में हम क्लिनिक को उन सवालों पर ढूंढने लायक बनाते हैं, जो पेशेंट सच में पूछते हैं।"),
    ]),
    "reel-wismo": dict(pair=("S8", "I4"), music="drive", hook="#21 Mid-Sentence Start", hook_score="55.8 OK", keyword="TRACK", src=["ship"], frames=[
        ({"kind": "statement", "eyebrow": "Couriers & D2C brands", "title": "...and your customer still doesn't know ==where the order is.==", "sub": "December, every day."},
         "...and your customer still doesn't know where the order is.",
         "...और कस्टमर को अब भी नहीं पता कि उसका ऑर्डर कहां है।"),
        ({"kind": "statement", "eyebrow": "The December inbox", "title": "\"Where is my order?\" ==On repeat.==", "sub": "WhatsApp, email, calls. Same question."},
         "Where is my order? On WhatsApp, on email, on the phone. All day, all December.",
         "मेरा ऑर्डर कहां है? WhatsApp पर, ईमेल पर, फ़ोन पर। पूरे दिसंबर, दिन भर।"),
        ({"kind": "statement", "eyebrow": "What AI does", "title": "Reads the courier scan. ==Drafts the reply.==", "sub": "Order number, last scan, delivery date."},
         "AI reads the courier tracking and drafts the reply. Order number, last scan, expected delivery.",
         "AI कूरियर की ट्रैकिंग पढ़ता है और जवाब ड्राफ्ट करता है। ऑर्डर नंबर, लास्ट स्कैन, डिलीवरी की तारीख।"),
        ({"kind": "statement", "eyebrow": "The guardrail", "title": "Delays and refunds: ==your team decides.==", "sub": "No promise the tracking can't back."},
         "Delays, refunds, lost parcels? Your team decides. The AI never promises a date it can't see.",
         "डिले, रिफ़ंड, खोया पार्सल? फ़ैसला आपकी टीम का। AI वो तारीख नहीं बताता, जो उसे दिखती नहीं।"),
        ({"kind": "statement", "eyebrow": "Your team", "title": "Keeps the ==hard conversations.==", "sub": "The easy questions get answered first."},
         "Your team keeps the hard conversations. The easy questions get answered first.",
         "मुश्किल बातें आपकी टीम के पास। आसान सवालों का जवाब पहले।"),
        ({"kind": "cta", "eyebrow": "AI automations", "title": "Comment ==TRACK==", "body": "Free 20-minute call on your order-status messages.", "button": "Comment TRACK"},
         "Comment TRACK. At Softnear, we build AI that answers where is my order, with your team in charge.",
         "कमेंट करो TRACK। Softnear में हम ऐसा AI बनाते हैं, जो बताए ऑर्डर कहां है, और कंट्रोल आपकी टीम के पास।"),
    ]),
    "reel-booking": dict(pair=("S9", "I6"), music="warm", hook="#26 The Superlative", hook_score="75.1 STRONG", keyword="BOOKING", src=["scapia"], frames=[
        ({"kind": "statement", "eyebrow": "Hotels & homestays", "title": "The fastest way to lose a New Year booking? ==A slow booking page.==", "sub": "Guests book on a phone."},
         "The fastest way to lose your New Year booking is a slow booking page.",
         "न्यू ईयर की बुकिंग खोने का सबसे तेज़ तरीका? धीमा बुकिंग पेज।"),
        ({"kind": "stat", "eyebrow": "Christmas & New Year", "big": "~40%", "title": "above regular room rates", "body": "Scapia data, 2026 season forecast."},
         "Christmas and New Year room rates are running about forty percent above regular dates. Guests paying more check everything twice.",
         "क्रिसमस और न्यू ईयर पर रूम रेट आम दिनों से करीब 40 परसेंट ज़्यादा हैं। ज़्यादा पैसे देने वाला गेस्ट हर चीज़ दो बार चेक करता है।"),
        ({"kind": "statement", "eyebrow": "Fix 1", "title": "Dates first. ==Total price next.==", "sub": "Taxes included. No surprise at the end."},
         "Fix one: dates first, then the total price with taxes. No surprise at the end.",
         "पहला: पहले तारीख, फिर टैक्स के साथ पूरा प्राइस। आख़िर में कोई सरप्राइज़ नहीं।"),
        ({"kind": "statement", "eyebrow": "Fix 2", "title": "Real photos of ==the room they'll get.==", "sub": "Not just the lobby."},
         "Fix two: real photos of the room they'll get. Not just the lobby.",
         "दूसरा: उसी रूम की असली फ़ोटो, जो गेस्ट को मिलेगा। सिर्फ़ लॉबी नहीं।"),
        ({"kind": "statement", "eyebrow": "Fix 3", "title": "UPI, card, or ==a WhatsApp button.==", "sub": "Let them pay, or ask first."},
         "Fix three: UPI or card on one screen, and a WhatsApp button for the guest who wants to ask first.",
         "तीसरा: एक ही स्क्रीन पर UPI या कार्ड, और WhatsApp बटन, उस गेस्ट के लिए जो पहले पूछना चाहता है।"),
        ({"kind": "cta", "eyebrow": "Booking UX design", "title": "Comment ==BOOKING==", "body": "Free 20-minute call on your hotel booking page.", "button": "Comment BOOKING"},
         "Comment BOOKING. At Softnear, we design booking pages guests finish on a phone.",
         "कमेंट करो BOOKING। Softnear में हम ऐसे बुकिंग पेज डिज़ाइन करते हैं, जो गेस्ट फ़ोन पर पूरे करें।"),
    ]),
    "reel-school": dict(pair=("S3", "I2"), music="uplift", hook="#20 Permission", hook_score="72.1 STRONG", keyword="UPDATE", src=["cbse"], frames=[
        ({"kind": "statement", "eyebrow": "Schools & coaching institutes", "title": "You don't need a new website. ==You need one you can edit.==", "sub": "The CBSE date sheet is out."},
         "You don't need a new school website. You need one your office can edit.",
         "आपको नई स्कूल वेबसाइट नहीं चाहिए। ऐसी वेबसाइट चाहिए, जिसे आपका ऑफ़िस ख़ुद एडिट कर सके।"),
        ({"kind": "statement", "eyebrow": "CBSE 2027", "title": "Board exams from ==16 February.==", "sub": "Practicals from 1 January for most schools."},
         "CBSE board exams start on the sixteenth of February. Practicals start in January. Parents check your website for every date.",
         "CBSE बोर्ड एग्ज़ाम 16 फ़रवरी से हैं। प्रैक्टिकल जनवरी से। पेरेंट्स हर तारीख आपकी वेबसाइट पर देखते हैं।"),
        ({"kind": "statement", "eyebrow": "The problem", "title": "Every notice waits ==for \"the website guy\".==", "sub": "Date sheets, circulars, holiday lists."},
         "But every notice waits for the website guy. Date sheets, circulars, holiday lists.",
         "पर हर नोटिस वेबसाइट वाले भैया का इंतज़ार करता है। डेट शीट, सर्कुलर, छुट्टियों की लिस्ट।"),
        ({"kind": "statement", "eyebrow": "The fix", "title": "Your office posts it, ==in a simple CMS.==", "sub": "Like attaching a file to an email."},
         "The fix is a simple CMS. Your office posts the notice, like attaching a file to an email.",
         "हल है एक आसान CMS। आपका ऑफ़िस नोटिस ख़ुद डालता है, जैसे ईमेल में फ़ाइल अटैच करते हैं।"),
        ({"kind": "statement", "eyebrow": "The guardrail", "title": "Staff post. ==The principal approves.==", "sub": "Nothing goes live by mistake."},
         "Staff post, the principal approves. Nothing goes live by mistake.",
         "स्टाफ़ डालता है, प्रिंसिपल अप्रूव करते हैं। ग़लती से कुछ लाइव नहीं होता।"),
        ({"kind": "cta", "eyebrow": "CMS development", "title": "Comment ==UPDATE==", "body": "Free 20-minute call on your school website.", "button": "Comment UPDATE"},
         "Comment UPDATE. At Softnear, we build school websites your office can update on its own.",
         "कमेंट करो UPDATE। Softnear में हम ऐसी स्कूल वेबसाइट बनाते हैं, जिसे आपका ऑफ़िस ख़ुद अपडेट कर सके।"),
    ]),
}

# ---------------------------------------------------------------- posts
P = []
add = P.append

# ======================= LinkedIn company (linkedin) =======================
add(dict(id="li-mon-eway", day="mon", platform="linkedin", type="post", pair=("S7", "I9"), pillar="Buyer pain + fix",
    hook="F15 Explain-to-Kids", angle="e-way bill 12 to 14 digits, check every field", keyword="EWAY", lang="english", src=["ewb"],
    research="T2, R2, R4", role="proven", hashtags=["#GST", "#manufacturing"],
    content="""On 1 January 2027, an e-way bill number gets two digits longer.

That's the whole change. GSTN's advisory of 4 November moves e-way bill numbers from 12 digits to 14, and consolidated e-way bill numbers from 10 digits to 11.

Explained simply: if a box on any of your screens only has room for 12 digits, the new number won't fit. Some systems will cut it short. Some will reject it. Nobody notices until a truck is waiting at the gate.

In a manufacturing company, that number lives in more places than the tax team expects:

→ the ERP field that stores it
→ the integration that pulls it from the e-way bill portal
→ the transporter's app or portal
→ dispatch PDFs, Excel exports and reconciliation reports

Before the holidays, we'd do three things:

1. List every system that stores or sends the number
2. Check each field length and validation rule, including the APIs
3. Test with a 14-digit number as soon as GSTN's sandbox has the new format

It's a small fix in December. It's an expensive surprise on 2 January.

Who owns this check in your company: tax, IT, or the ERP vendor?

P.S. If your ERP talks to the GST portals through custom integrations, DM us EWAY for a free 20-minute call. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Manufacturers & transporters", "title": "E-way bill numbers: ==12 digits → 14.==",
             "sub": "From 1 January 2027. Will every system fit it?", "chips": ["ERP field", "Portal integration", "?Exports & reports"]}]))

add(dict(id="li-tue-clinic", day="tue", platform="linkedin", type="post", pair=("S10", "I7"), pillar="Buyer pain + fix",
    hook="F18 False-Binary Dissolve", angle="Google Dec update: Google vs patients is false choice", keyword="CLINIC", lang="english", src=["google_dec"],
    research="T1, R2, R5", role="proven", hashtags=["#healthcare", "#SEO"],
    content="""Clinic owners usually frame SEO as a choice. Write for Google, or write for patients?

Google has just answered that for them. On 24 November it pre-announced a December core update, and said the focus is on understanding longer, multi-part questions.

That's how patients already search. Nobody types "dentist". They type "dentist near me open on Sunday" or "which doctor for knee pain after running".

So "SEO content" versus "patient content" is a false choice. The page that answers the patient's whole question is the page Google is trying to find.

What that looks like on a clinic or hospital website:

→ one page per treatment: what it is, which doctor does it, how long it takes, what to bring
→ the same timings, address and doctors on the website and the Google Business Profile
→ the questions your front desk answers every day, answered on the page: insurance, parking, Sunday hours

None of this is a trick for one update. It's the page you'd want if you were the patient.

Clinic owners and hospital marketing heads: which question does your front desk answer most often?

P.S. DM us CLINIC for a free 20-minute call on how your clinic shows up on Google. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Clinics & hospitals", "title": "Patients don't search \"dentist\". ==They ask a whole question.==",
             "sub": "Google's December update is about exactly that.", "chips": ["One page per treatment", "Same timings everywhere", "?Front-desk answers"]}]))

add(dict(id="li-wed-wismo", day="wed", platform="linkedin", type="carousel", pair=("S8", "I4"), pillar="How we build / AI",
    hook="F4 Time-Anchor (17 Dec)", angle="where is my order: AI drafts, people decide", keyword="TRACK", lang="english", src=["ship"],
    research="T3, R2, R7", role="variation", hashtags=["#logistics", "#AIautomation"],
    content="""17 December is the last day to send a parcel with USPS Ground Advantage and expect it by Christmas. FedEx Ground's 5-day cut-off is the same day.

Every courier, 3PL and D2C brand knows what the week after looks like in the support inbox. One question, asked every possible way: "Where is my order?"

In the US alone, "where is my order" is searched about 1,900 times a month on Google, and the trend is up.

The answer almost always exists already. It sits in the courier's tracking data. Someone on your team copies it from one screen and types it into another.

That's the kind of work we'd automate first, because it repeats:

1. The AI agent reads the message on WhatsApp or email and finds the order
2. It pulls the latest courier scan and drafts the reply: where the parcel is and the expected delivery date
3. Anything that needs a decision goes to a person: a delay, a lost parcel, a refund, an angry customer

The agent never promises a date the tracking doesn't show.

Your team stops being a copy-paste desk in the busiest weeks of the year, and keeps the conversations that need judgement. The three slides show the flow.

Couriers and D2C founders: how much of your December support is order status?

P.S. DM us TRACK for a free 20-minute call on your order-status messages. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Couriers, 3PLs & D2C", "title": "\"Where is my order?\" ==Every December.==",
             "sub": "The answer is already in your tracking data.", "chips": ["WhatsApp", "Email", "?Courier scan"]},
            {"kind": "list", "eyebrow": "How the agent works", "title": "Read. Look up. ==Draft.==",
             "items": [{"text": "Reads the WhatsApp or email and finds the order"}, {"text": "Pulls the latest courier scan"},
                       {"text": "Drafts the reply with the delivery date"}], "highlight": 2},
            {"kind": "point", "eyebrow": "The guardrail", "title": "Delays, refunds, lost parcels: ==a person decides.==",
             "body": "The agent never promises a date the tracking doesn't show. Your team keeps the conversations that need judgement."}]))

add(dict(id="li-thu-booking", day="thu", platform="linkedin", type="post", pair=("S9", "I6"), pillar="Buyer pain + fix",
    hook="F10 Contrarian", angle="peak season: take steps out of booking flow", keyword="BOOKING", lang="english", src=["scapia"],
    research="T4, R2, R5", role="proven", hashtags=["#hospitality", "#UXdesign"],
    content="""A higher room rate doesn't make a guest book faster. It makes them check everything twice.

Scapia's festive-season data puts Christmas and New Year's Eve room rates at nearly 40% above regular dates, and booking lead times up from about 20 days to 29. Guests are planning New Year stays right now, mostly on their phones, and they're comparing.

The usual instinct in peak season is to add more: more offers, more pop-ups, more banners. We'd go the other way and take things out of the booking flow.

What we'd check on a hotel or homestay booking page this week:

→ dates first, then the total price with taxes, on the first screen
→ photos of the room category the guest is booking, not only the lobby
→ cancellation terms in one line, before payment
→ UPI and cards on one screen, plus a WhatsApp button for the guest who wants to ask first
→ the whole flow tested on a mid-range Android phone on mobile data

A booking engine doesn't need a rebuild for this. It needs someone to book a room on it the way a guest would, and remove every step that makes them hesitate.

Hoteliers: where do your guests drop off, at the dates, the price or the payment?

P.S. DM us BOOKING for a free 20-minute call on your booking flow. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Hotels & homestays", "title": "Peak season? ==Take steps out.==",
             "sub": "Guests paying more check everything twice.", "chips": ["Dates first", "Total price with taxes", "?UPI + WhatsApp"]}]))

add(dict(id="li-fri-school", day="fri", platform="linkedin", type="post", pair=("S3", "I2"), pillar="Offer",
    hook="F6 Comment-Gate (DM, approved offers only)", angle="school website your office can update", keyword="UPDATE", lang="english", src=["cbse"],
    research="T5, R2, R4", role="proven", hashtags=["#education", "#WordPress"],
    content="""CBSE's 2027 board exams start on 16 February, and practicals for most schools start on 1 January. Parents will look for every one of those dates on your school website.

If posting a date sheet means emailing a PDF to a developer and waiting, this one is for you.

We build school and coaching-institute websites on a CMS your office can run:

→ a notices page where staff upload a circular or date sheet like an email attachment
→ roles, so a teacher drafts, the principal approves, and nothing goes live by mistake
→ admissions, fee-payment links and the parent portal kept where parents already look
→ pages that open fast on a parent's phone

Many schools don't need a new website for this. Often the current design can be kept and moved onto WordPress or a headless CMS.

The offer: DM us UPDATE and we'll set up a free 20-minute call, look at how your site is updated today, and send a free cost and timeline estimate.

Principals and school administrators: who updates your website today?""",
    slides=[{"kind": "headline", "eyebrow": "Schools & coaching institutes", "title": "Your office posts the notice. ==The principal approves.==",
             "sub": "A school website you can update yourself.", "chips": ["Date sheets", "Circulars", "?No waiting"]}]))

add(dict(id="li-sat-proof", day="sat", platform="linkedin", type="post", pair=None, pillar="Proof and people",
    hook="F14 Named Gratitude", angle="badges are a start, proof is what you ship", keyword="", lang="english", src=[],
    research="T1 + T6 (a week of platform news), R7", role="proven", hashtags=["#softwaredevelopment"],
    content="""Four badges sit on our website: Google Partner, AWS Partner Network, Meta Ads Expert and Microsoft Advertising certified.

This was a big week for those platforms. AWS spent five days announcing tools for AI agents, and Google pre-announced a December search update.

Badges don't make anyone an expert in either. They're a starting point for your questions, not the answer.

The rest of our proof is quieter:

→ 500+ mobile app projects delivered
→ a 4.8 rating on Clutch
→ an NDA signed before anyone sees a line of your code
→ dedicated developers onboarded within 72 hours, with a 7-day risk-free trial

What we've learned building for clients in India, the USA, the UK and Europe since 2018 is simple. A badge gets you the first call. The second call depends on what you shipped since the last one.

So, a thank-you to every client who took the time to review us on Clutch. Those reviews do more for the next client than any badge.

Buyers: what do you actually check before you shortlist a development partner?""",
    slides=[{"kind": "stat", "eyebrow": "Since 2018", "big": "500+", "title": "mobile app projects delivered",
             "body": "4.8 on Clutch · Google Partner · AWS Partner Network · Meta Ads Expert · Microsoft Advertising certified"}]))

add(dict(id="li-sun-video", day="sun", platform="linkedin", type="reel", pair=("S10", "I7"), pillar="Offer",
    hook="#19 The Deadline", angle="video: 3 clinic fixes before Google update", keyword="CLINIC", lang="english", src=["google_dec"],
    research="T1, R1, R7", role="variation", hashtags=["#healthcare", "#SEO"], reel="reel-clinic",
    content="""Google's December core update is about longer, multi-part questions. That's exactly how patients search for a clinic.

This short video shows the three fixes we'd make on a clinic website before it rolls out:

1. One page per treatment
2. The same timings, address and doctors on your site and your Google profile
3. Answers to the questions your front desk hears every day

If you run a clinic, or the marketing for a hospital, DM us CLINIC for a free 20-minute call. Link in the first comment.

Which of the three is missing on your site?"""))

# ======================= Instagram (instagram) =======================
add(dict(id="ig-mon-reel-clinic", day="mon", platform="instagram", type="reel", pair=("S10", "I7"), pillar="Buyer pain + fix",
    hook="#19 The Deadline", angle="clinic pages must answer whole questions", keyword="CLINIC", lang="hindi", src=["google_dec"],
    research="T1, R1, R5", role="proven", hashtags=["#clinicseo", "#dentalclinic", "#googlecoreupdate"], reel="reel-clinic",
    content="""Clinic owners: comment CLINIC and we'll set up a free 20-minute call on how your clinic shows up on Google.

Clinic SEO is about to change: Google has pre-announced its December core update, and it's about longer, multi-part questions. Patients already search like that: "dentist near me open on Sunday", not "dentist". That's the kind of search this google core update is about.

3 fixes before it rolls out:
1. One page per treatment
2. The same timings, address and doctors on your website and Google profile
3. Answers to the questions your front desk hears every day"""))

add(dict(id="ig-tue-reel-wismo", day="tue", platform="instagram", type="reel", pair=("S8", "I4"), pillar="Buyer pain + fix",
    hook="#21 Mid-Sentence Start", angle="where is my order: AI drafts from courier scan", keyword="TRACK", lang="hindi", src=[],
    research="T3, R1, R5", role="proven", hashtags=["#whatsappordertracking", "#d2cbrand", "#ecommerceindia"], reel="reel-wismo",
    content="""D2C brands and couriers: comment TRACK for a free 20-minute call on WhatsApp order tracking and order-status replies.

December has a favourite question. "Where is my order?" It lands on WhatsApp, on email and on the phone, all through Christmas and New Year, and the answer is already sitting in your courier's tracking for someone to copy across by hand.

We build AI that reads the message, checks the courier scan and drafts the reply.

Your team decides the rest. Delays, refunds and lost parcels stay with people, and the AI never promises a date it can't see."""))

add(dict(id="ig-wed-reel-booking", day="wed", platform="instagram", type="reel", pair=("S9", "I6"), pillar="Buyer pain + fix",
    hook="#26 The Superlative", angle="New Year bookings: 3 booking-page fixes", keyword="BOOKING", lang="hindi", src=["scapia"],
    research="T4, R1, R5", role="proven", hashtags=["#hotelbookingengine", "#homestay", "#hotelmarketing"], reel="reel-booking",
    content="""Hotel and homestay owners: comment BOOKING for a free 20-minute call on your booking page.

Christmas and New Year room rates are running about 40% above regular dates this season, according to Scapia's data.

So guests check everything twice. They're on a phone, it's late, and they've got three other hotels open in other tabs while they decide whether your price is the real price.

3 fixes we'd make to your hotel booking engine before 31 December:
1. Dates first, then the total price with taxes
2. Real photos of the room they'll get
3. UPI or card on one screen, plus a WhatsApp button"""))

add(dict(id="ig-thu-reel-school", day="thu", platform="instagram", type="reel", pair=("S3", "I2"), pillar="Buyer pain + fix",
    hook="#20 Permission", angle="no new school site, one your office can edit", keyword="UPDATE", lang="hindi", src=["cbse"],
    research="T5, R1, R5", role="proven", hashtags=["#schoolwebsite", "#cbse2027", "#schoolmanagement"], reel="reel-school",
    content="""Principals and school admins: comment UPDATE for a free 20-minute call on your school website.

CBSE board exams start on 16 February 2027. Practicals start on 1 January for most schools, and parents will check your website for every date sheet, every circular and every holiday list between now and March.

Does each notice wait for "the website guy"?

Then you don't need a new website. You need a CMS your office can use: staff upload it, the principal approves it, and parents see it the same day."""))

add(dict(id="ig-fri-eway", day="fri", platform="instagram", type="post", pair=("S7", "I9"), pillar="Buyer pain + fix",
    hook="#19 The Deadline (static)", angle="EXPERIMENT Hindi caption: e-way bill 14 digits", keyword="EWAY", lang="hindi", src=["ewb"],
    research="T2, R6 (experiment: Hindi caption on all 3 IG singles; image, slot and CTA unchanged)", role="experiment", hashtags=["#ewaybill", "#gstupdate", "#manufacturing"],
    content="""फ़ैक्ट्री या ट्रेडिंग बिज़नेस चलाते हैं? 1 जनवरी 2027 से ई-वे बिल नंबर 12 नहीं, 14 अंकों का होगा।

GSTN की 4 नवंबर 2026 की एडवाइज़री के मुताबिक़ कंसॉलिडेटेड ई-वे बिल नंबर भी 10 से 11 अंकों का हो जाएगा।

अब सोचिए। आपके ERP, Tally रिपोर्ट, ट्रांसपोर्टर पोर्टल या Excel शीट में नंबर की जगह सिर्फ़ 12 अंकों की है, तो 2 जनवरी को नया नंबर कट सकता है या रिजेक्ट हो सकता है, और ट्रक गेट पर खड़ा रहेगा।

छुट्टियों से पहले एक बार चेक कर लीजिए।

Comment EWAY करो, Softnear की टीम 20 मिनट की फ्री कॉल पर आपके सिस्टम देखेगी।""",
    slides=[{"kind": "headline", "eyebrow": "Manufacturers & traders", "title": "E-way bill numbers: ==12 digits → 14.==",
             "sub": "From 1 January 2027. Will your software fit it?", "chips": ["ERP field", "Transporter portal", "?Excel exports"]}]))

add(dict(id="ig-sat-clinic", day="sat", platform="instagram", type="post", pair=("S10", "I7"), pillar="Offer",
    hook="#10 If This, Then Watch (static)", angle="EXPERIMENT Hindi caption: search like a patient", keyword="CLINIC", lang="hindi", src=["google_dec"],
    research="T1, R5, R6 (Hindi-caption experiment; also keeps R5: the CLINIC reel ran in Hindi on IG this week)", role="experiment", hashtags=["#clinicseo", "#physiotherapy", "#dentist"],
    content="""डॉक्टर्स: Google का December 2026 अपडेट आ रहा है। क्या आपकी clinic SEO तैयार है?

एक बार पेशेंट की तरह चेक कीजिए। अपना ट्रीटमेंट पूरे सवाल की तरह सर्च कीजिए, जैसे "physio near me open Saturday for back pain"। क्या आपका पेज उसका जवाब देता है? डॉक्टर का नाम, टाइमिंग, और पहली विज़िट में क्या होगा?

अगर नहीं, तो Comment CLINIC करो। Softnear की टीम 20 मिनट की फ्री कॉल पर बताएगी कि गूगल पर आपका क्लिनिक कैसे दिखता है।""",
    slides=[{"kind": "statement", "eyebrow": "Clinics & hospitals", "title": "Search your clinic ==like a patient.==",
             "sub": "A full question, not one word. Does your page answer it?"}]))

add(dict(id="ig-sun-wismo", day="sun", platform="instagram", type="post", pair=("S8", "I4"), pillar="Offer",
    hook="offer (static)", angle="EXPERIMENT Hindi caption: busiest question written", keyword="TRACK", lang="hindi", src=[],
    research="T3, R5, R6 (Hindi-caption experiment; also keeps R5: the TRACK reel ran in Hindi on IG this week)", role="experiment", hashtags=["#whatsappbusiness", "#d2cindia", "#ecommerce"],
    content="""Christmas और New Year पर WhatsApp से बेच रहे हैं?

आपका सबसे बड़ा सपोर्ट सवाल पहले से लिखा हुआ है: "मेरा ऑर्डर कहां है?" यानी where is my order।

Softnear D2C ब्रांड्स और कूरियर कंपनियों के लिए ऐसा AI बनाता है, जो आपके कूरियर की ट्रैकिंग से WhatsApp या ईमेल पर जवाब ड्राफ्ट करे। डिले या रिफ़ंड वाली बात पर फ़ैसला आपकी टीम का।

Comment TRACK करो, 20 मिनट की फ्री कॉल और फ्री cost और timeline estimate के लिए।""",
    slides=[{"kind": "headline", "eyebrow": "D2C brands & couriers", "title": "Your busiest question is ==already written.==",
             "sub": "\"Where is my order?\" AI drafts it. Your team approves.", "chips": ["Courier scan", "Draft reply", "?Team approves"]}]))

# ======================= Facebook (facebook) =======================
add(dict(id="fb-mon-reel-wismo", day="mon", platform="facebook", type="reel", pair=("S8", "I4"), pillar="Buyer pain + fix",
    hook="#21 Mid-Sentence Start", angle="online shops: where is my order", keyword="TRACK", lang="hindi", src=[],
    research="T3, R1, R8", role="proven", hashtags=["#smallbusiness"], reel="reel-wismo",
    content="""If you run an online shop or a delivery business, you already know December's favourite question.

"Where is my order?"

It arrives on WhatsApp, on email and on the phone, all through Christmas and New Year, and the answer is usually sitting in your courier's tracking while someone on your staff copies it across by hand until 10 at night.

We'd fix that. Our AI reads the WhatsApp message, checks the tracking and drafts the reply. You approve anything about delays or refunds.

How many of these do you answer in a day? Comment TRACK and Softnear will set up a free 20-minute call."""))

add(dict(id="fb-tue-reel-booking", day="tue", platform="facebook", type="reel", pair=("S9", "I6"), pillar="Buyer pain + fix",
    hook="#26 The Superlative", angle="homestays: New Year guests book on phones", keyword="BOOKING", lang="hindi", src=[],
    research="T4, R1, R8", role="proven", hashtags=["#homestay"], reel="reel-booking",
    content="""Own a hotel, homestay or guest house in Goa, Manali or Mussoorie? Your Christmas and New Year guests are booking right now.

They're on their phones. They're paying more than usual, so they check everything you show them, twice.

Here's what we'd do. Show the dates first, and then the full price with taxes, long before the last step, so nobody gets a surprise at payment. Use real photos of the room they'll get, and put UPI and a WhatsApp button on the same screen.

Where do your guests usually stop: the price, the photos or the payment? Comment BOOKING for a free 20-minute call with Softnear."""))

add(dict(id="fb-wed-reel-school", day="wed", platform="facebook", type="reel", pair=("S3", "I2"), pillar="Buyer pain + fix",
    hook="#20 Permission", angle="schools: update your own website", keyword="UPDATE", lang="hindi", src=[],
    research="T5, R1, R8", role="proven", hashtags=["#schoolwebsite"], reel="reel-school",
    content="""Running a school, a coaching centre or a tuition class? The CBSE board exams start on 16 February, practicals start on 1 January, and between now and March parents will check your website for every date sheet, every circular and every holiday list.

Still waiting for a developer each time?

There's a simpler way. We'd give you a website your office updates itself, with the principal approving before anything goes live.

Comment UPDATE and Softnear will set up a free 20-minute call."""))

add(dict(id="fb-thu-eway", day="thu", platform="facebook", type="post", pair=("S7", "I9"), pillar="Buyer pain + fix",
    hook="plain-language deadline", angle="14-digit e-way bill, check your software", keyword="EWAY", lang="english", src=["ewb"],
    research="T2, R8", role="proven", hashtags=["#GST", "#ewaybill"],
    content="""Factory owners and traders: from 1 January 2027, e-way bill numbers will be 14 digits long instead of 12.

That's from the GSTN advisory of 4 November.

Sounds small. But if your billing software, your Tally reports, your ERP or the transporter's portal only has room for 12 digits, the new number can get cut off or rejected, and you'll find out on 2 January with a truck waiting at the gate.

Check it before Christmas.

Do you know which software in your business stores the e-way bill number? Comment EWAY and we'll set up a free 20-minute call with Softnear.""",
    slides=[{"kind": "headline", "eyebrow": "Factories & traders", "title": "From 1 January: ==14-digit e-way bills.==",
             "sub": "Does your billing software have room for 2 more digits?", "chips": ["Billing software", "ERP", "?Transporter portal"]}]))

add(dict(id="fb-fri-clinic", day="fri", platform="facebook", type="post", pair=("S10", "I7"), pillar="Buyer pain + fix",
    hook="plain-language search shift", angle="patients type whole questions", keyword="CLINIC", lang="english", src=["google_dec"],
    research="T1, R8", role="proven", hashtags=["#clinic", "#doctor"],
    content="""Doctors and clinic owners: patients don't just search "dentist" or "physio" on Google anymore.

They type a whole question. "Physio near me open Saturday for back pain." "Child specialist in Andheri who sees patients on Sunday."

Google says its December update is about understanding exactly these longer questions. A clinic page that answers them, with the doctor's name, the timings and what to expect on the first visit, gives patients a reason to pick you.

What do patients ask at your reception most often? Comment CLINIC for a free 20-minute call with Softnear.""",
    slides=[{"kind": "headline", "eyebrow": "Doctors & clinics", "title": "Patients type ==a whole question.==",
             "sub": "\"Physio near me open Saturday for back pain\"", "chips": ["Doctor", "Timings", "?What to expect"]}]))

add(dict(id="fb-sat-wismo", day="sat", platform="facebook", type="post", pair=("S8", "I4"), pillar="Offer",
    hook="offer", angle="WhatsApp sellers: AI drafts tracking replies", keyword="TRACK", lang="hindi", src=[],
    research="T3, R8 (Hindi caption: R5, the TRACK reel ran in Hindi on FB Mon)", role="proven", hashtags=["#onlinebusiness"],
    content="""छोटे ऑनलाइन सेलर्स: अगर आप WhatsApp पर ऑर्डर लेते हैं और कूरियर से भेजते हैं, तो दिसंबर का मतलब है एक ही ट्रैकिंग अपडेट बार-बार टाइप करना, अक्सर रात 9 बजे के बाद भी।

हम ऐसा AI सेट कर सकते हैं, जो कूरियर की ट्रैकिंग से जवाब ड्राफ्ट करे। आप पढ़िए, और send दबाइए। डिले या रिफ़ंड जैसी मुश्किल बात पर फ़ैसला आपका।

Comment TRACK करो, 20 मिनट की कॉल के बाद Softnear आपको फ्री cost और timeline estimate भेजेगा।

आप किस कूरियर से भेजते हैं?""",
    slides=[{"kind": "statement", "eyebrow": "WhatsApp sellers", "title": "Stop typing ==the tracking update.==",
             "sub": "AI drafts it from the courier. You tap send."}]))

add(dict(id="fb-sun-booking", day="sun", platform="facebook", type="post", pair=("S9", "I6"), pillar="Offer",
    hook="offer", angle="homestay booking page, free estimate", keyword="BOOKING", lang="hindi", src=[],
    research="T4, R8 (Hindi caption: R5, the BOOKING reel ran in Hindi on FB Tue)", role="proven", hashtags=["#homestay", "#hotel"],
    content="""होमस्टे और छोटे होटल ओनर्स: न्यू ईयर के गेस्ट अभी बुकिंग कर रहे हैं, ज़्यादातर फ़ोन से, Instagram या गूगल पर आपको ढूंढकर। क्या आपका बुकिंग पेज उनके लिए आसान है?

हम ऐसे बुकिंग पेज डिज़ाइन करते हैं जो शुरुआत में ही पूरा प्राइस दिखाएं, Android फ़ोन पर जल्दी खुलें, और एक स्टेप में UPI लें।

Comment BOOKING करो, Softnear के साथ 20 मिनट की फ्री कॉल और फ्री cost और timeline estimate के लिए।

बुकिंग से पहले गेस्ट आपसे सबसे ज़्यादा क्या पूछते हैं?""",
    slides=[{"kind": "headline", "eyebrow": "Homestays & small hotels", "title": "New Year guests are ==booking now.==",
             "sub": "Full price up front. Fast on a phone. UPI.", "chips": ["Dates", "Full price", "?Pay by UPI"]}]))

# ======================= Threads (threads) =======================
add(dict(id="th-mon-booking", day="mon", platform="threads", type="post", pair=("S9", "I6"), pillar="Opinion",
    hook="question", angle="which step loses New Year guests", keyword="", lang="english", src=["scapia"],
    research="T4, R9", role="", hashtags=["#hospitality"],
    content="""Hoteliers, quick one before Christmas.

New Year room rates are running about 40% above regular dates this season, according to Scapia's data. Guests paying more check everything twice.

So what makes a guest drop out of your booking page most often: the price showing up late, the photos, or the payment step?"""))

add(dict(id="th-tue-school", day="tue", platform="threads", type="post", pair=("S3", "I2"), pillar="Buyer pain + fix",
    hook="question + DM", angle="date sheet on your website yet?", keyword="UPDATE", lang="english", src=["cbse"],
    research="T5, R9 (DM 1 of 2)", role="", hashtags=["#education"],
    content="""Schools: the CBSE date sheet came out on 6 November, and practicals start on 1 January.

Is it on your website yet?

Or is it still sitting in someone's inbox, waiting for "the website guy" to find a free afternoon before the Christmas break while parents keep calling the school office to ask for the dates?

Fixable. A notices page your office updates itself is a small build. DM us UPDATE."""))

add(dict(id="th-wed-eway", day="wed", platform="threads", type="post", pair=("S7", "I9"), pillar="Opinion",
    hook="question", angle="who checks the 12-digit fields", keyword="", lang="english", src=["ewb"],
    research="T2, R9", role="", hashtags=["#GST"],
    content="""1 January 2027: e-way bill numbers go from 12 digits to 14.

Somewhere in India, an ERP field, an Excel template or a transporter portal was built for exactly 12 digits, years ago, by someone who's since left.

Who's checking yours this month? Your tax team, IT, or nobody yet?""",
    slides=[{"kind": "statement", "eyebrow": "1 January 2027", "title": "12 digits ==→ 14.==", "sub": "Every e-way bill field. Checked yet?"}]))

add(dict(id="th-thu-clinic", day="thu", platform="threads", type="post", pair=("S10", "I7"), pillar="Opinion",
    hook="question", angle="does your site answer the whole question", keyword="", lang="english", src=["google_dec"],
    research="T1, R9", role="", hashtags=["#SEO"],
    content="""Google says its December core update is about longer, multi-part questions.

That's not new for clinics. Patients have searched like that for years: "dentist near me open on Sunday", or "physio in Pune for a frozen shoulder who takes insurance".

So, clinic owners. Does your website answer the whole question, or does it just say "Dental care"?"""))

add(dict(id="th-fri-wismo", day="fri", platform="threads", type="post", pair=("S8", "I4"), pillar="Buyer pain + fix",
    hook="opinion + DM", angle="busiest question already answered", keyword="TRACK", lang="english", src=[],
    research="T3, R9 (DM 2 of 2)", role="", hashtags=["#ecommerce"],
    content="""December's most-asked support question has one answer, and it already sits in your courier's tracking data.

"Where is my order?"

At Softnear we build AI that drafts that reply on WhatsApp and email before Christmas gets busy, and leaves delays and refunds to your team. DM us TRACK.

What's your busiest support question this month?""",
    slides=[{"kind": "statement", "eyebrow": "December support", "title": "\"Where is my order?\" ==Already answered.==", "sub": "It's in your courier's tracking data."}]))

add(dict(id="th-sat-ai", day="sat", platform="threads", type="post", pair=None, pillar="Opinion",
    hook="question", angle="message you'd never let AI send alone", keyword="", lang="english", src=[],
    research="T6, R9", role="", hashtags=["#AI"],
    content="""What's one message you'd never let AI send without a person reading it first?

Ours is simple. Anything with a price, a delivery date or a refund in it waits for a human at Softnear, every time, even when the AI draft looks perfect on a busy Saturday night in December.

What's on your list?"""))

add(dict(id="th-sun-scope", day="sun", platform="threads", type="post", pair=None, pillar="Opinion",
    hook="question", angle="most expensive small change", keyword="", lang="english", src=[],
    research="Section 5, R9 (brand position 1)", role="", hashtags=["#startups"],
    content="""Founders: what's the most expensive "small change" you've ever asked a developer for?

The ones we hear most sound harmless. "Can it just email the Excel report to the CEO every Monday?" Tiny. Then it needs a scheduler, a template and a permissions check.

Most software projects don't fail on bad code. They fail on scope that nobody wrote down in January and that everybody remembers differently by June, right about when the invoice arrives and the launch date has moved twice."""))

# ======================= LinkedIn personal (linkedin_personal) =======================
add(dict(id="lp-mon-agents", day="mon", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="A10 Learning Gate (F18 + F20)", angle="agent rules belong outside the agent", keyword="", lang="english", src=["aws"],
    research="T6, Section 5, R8 (brand position 3)", role="", hashtags=["#AIagents"],
    content="""There are two easy answers to "how do we let AI agents act for the business?" Both are wrong.

Ban them from anything that matters? People paste customer data into a chatbot on the side, and you've lost control anyway.

Review every single output? That works for a week. Then the reviewer becomes the bottleneck, starts approving without reading, and you're back to no control.

Both fail for the same reason. They treat the agent's judgement as the thing to manage. The thing to manage is the rules.

This week AWS announced a tool that lets teams write agent rules in plain language and enforces them outside the agent, and gave each agent its own identity. Whatever you think of the product, the idea is right. The rule shouldn't live in the prompt, where the agent can talk itself out of it.

How I'd set it up for a client:

Week one, the agent drafts and a person approves everything.
Then we look at what the person changed. The cases they never change become automatic.
Anything with a price, a date promise, a refund or personal data stays with a person, permanently, enforced in code.

Month one, heavy review. Month six, people only see the new cases.

CTOs and founders: where do the rules for your AI agents live today?""",
    slides=[{"kind": "statement", "eyebrow": "A note from our co-founder", "title": "The rule shouldn't live ==in the prompt.==",
             "sub": "Agents draft. Rules sit outside. People keep the decisions that commit you."}]))

add(dict(id="lp-tue-also", day="tue", platform="linkedin_personal", type="post", pair=("S1", "I5"), pillar="Conviction",
    hook="F13 Bait-and-Switch (statement line 1)", angle="'also' is the most expensive word", keyword="", lang="english", src=[],
    research="Section 5 (year-end scoping), R8 (positions 1, 2; P.S. service mention 1 of 2)", role="", hashtags=["#startups", "#productmanagement"],
    content="""The most expensive word in a software project is "also".

"Can it also send a WhatsApp reminder?"
"Can admins also export to Excel?"
"Can we also have a mobile app for launch?"

Each one sounds small. Each one is reasonable. Together, they're how a short project becomes a long one, and nobody can point to the day it happened.

I've come to believe most software projects don't fail on bad code. They fail on scope that kept growing while everyone was being polite.

December is when a lot of 2027 projects get scoped. Here's what I'd do with every "also" that comes up:

→ write it down, with who asked for it and why
→ ask what it replaces, because the time has to come from somewhere
→ put it on a "version two" list everyone can see
→ agree that version one ships without it

Version one should be smaller than the client wants. That isn't being difficult. It's the fastest way to find out which "also" actually mattered.

Founders: what's the "also" you're glad you said no to?

P.S. If you're scoping a web or app project for 2027, Softnear does a free cost and timeline estimate. Link in the first comment."""))

add(dict(id="lp-wed-hiring", day="wed", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="F10 Contrarian", angle="test reading code, not typing", keyword="", lang="english", src=[],
    research="Section 5 (hiring when AI writes the first draft), R8", role="", hashtags=["#hiring"],
    content="""Typing speed is the least useful thing to test in a developer interview now.

AI tools write a decent first draft of most code. What they don't do is notice that the draft quietly breaks something three files away, or that it closes the ticket but not the problem behind it.

So the skill worth testing has shifted from writing to reading.

What I'd change in a developer interview today:

→ hand over a pull request with a subtle bug and ask for a review, instead of a blank editor and a puzzle
→ ask them to explain someone else's code back in plain words
→ watch what they ask before they start. Good developers ask about the user and the edge cases first
→ ask when they would refuse to use AI for a task, and why

The developers who'll matter most in 2027 aren't the ones who type fastest. They're the ones who can calmly tell you why the code that looks finished isn't.

Engineering leads: has your interview changed since AI started writing first drafts?"""))

add(dict(id="lp-thu-honest", day="thu", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="F13 Bait-and-Switch", angle="a website alone won't bring customers", keyword="", lang="english", src=[],
    research="Section 5 (honesty sells, content library), R8 (brand position 6)", role="", hashtags=["#smallbusiness"],
    content="""We build websites for a living, and I still tell small business owners that a website won't bring them customers.

It sounds like bad sales. It's the most useful thing I can say in a first call.

A website is a net. A good net matters: it shows the price, earns trust and gives people a button to press. But a net on dry land catches nothing. The water is somewhere else:

→ ads, which cost money
→ Google, which costs time
→ social media, which costs effort

The owner who builds a beautiful website and waits ends up with a beautiful, dry net. The owner who runs ads to a weak website pours the ad money into the water.

You need both. And the honest order is usually this: decide where your customers will come from first, then build the website that turns them into customers.

Business owners: where do your website visitors actually come from? If the answer is "I don't know", that's the first thing to fix.""",
    slides=[{"kind": "statement", "eyebrow": "A note from our co-founder", "title": "A website is the net. ==Customers are in the water.==",
             "sub": "Ads cost money. Google costs time. Social costs effort."}]))

add(dict(id="lp-fri-story", day="fri", platform="linkedin_personal", type="post", pair=None, pillar="Story",
    hook="F11 Emotional Cold-Open", angle="a decision I'd make differently", keyword="", lang="english", src=[],
    research="Section 5 (founder-stories.md 'Stories wanted'), R8", role="", hashtags=["#founders"], needs_story=True,
    content="""{{story: one sentence that drops the reader into the moment you realised a decision had been wrong. No client names.}}

That was {{story: roughly when (year)}}. Softnear had been running since 2018, and I was sure I'd made the right call.

The decision was {{story: what you decided, in one line}}.

What went wrong: {{story: what happened because of it, the cost in time, trust or a client relationship, with no names or private numbers}}.

If I made that decision again today, I'd {{story: what you would do differently}}.

The lesson I took from it, and still repeat to the team: {{story: the rule in one sentence}}.

Every company has a decision like this. Most never talk about it, which is a shame, because it's usually where a company's best rules come from.

Founders: what's a decision you'd make differently today?"""))

add(dict(id="lp-sat-questions", day="sat", platform="linkedin_personal", type="post", pair=("S13", "I5"), pillar="Proof",
    hook="F15 Explain-to-Kids (list)", angle="6 questions before the price", keyword="", lang="english", src=[],
    research="Section 5 (building in India for global clients), R8 (positions 4, 5; P.S. service mention 2 of 2)", role="", hashtags=["#outsourcing", "#startups"],
    content="""If you're hiring a development team in another country for the first time, here are the questions I'd ask before the price.

1. Who exactly will write the code, and can I speak to them before we start?
2. Do you sign an NDA before I share anything?
3. What happens if a developer leaves halfway through?
4. How quickly do you reply, and who replies?
5. Can I start with a short trial instead of a long contract?
6. Who owns the code, the domain and the accounts from day one?

None of these are trick questions. A good team answers them on the first call without checking with anyone.

For the record, some of our answers at Softnear: an NDA before any code is shared, a reply to every enquiry within one business day, dedicated developers onboarded within 72 hours, and a 7-day risk-free trial.

The question I'd add after all of those: "Tell me about a project that went badly, and what you changed." The answer tells you more than any portfolio.

Founders and CTOs: what's the one question you wish you'd asked your last outsourcing partner?

P.S. If you're short of React, Node.js or Python developers, the 7-day trial details are in the first comment."""))

add(dict(id="lp-sun-rewrite", day="sun", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="F18 False-Binary Dissolve", angle="replace the part that hurts first", keyword="", lang="english", src=[],
    research="Section 5 (year-end scoping), R8 (brand position 2; buyer: enterprise IT leads)", role="", hashtags=["#legacymodernization"],
    content="""Every December, someone decides that next year is the year the old system finally gets rewritten.

There are usually two options on the table. Rewrite everything from scratch, or keep living with it.

Both are expensive. The rewrite takes longer than anyone plans, and the old system still has to run the business until the new one is ready. Living with it means paying the same pain every month, quietly.

There's a third option that almost always gets skipped: replace the part that hurts most, and leave the rest alone for now.

→ find the one workflow where the old system costs the most time or the most errors
→ build that piece new, with a clean API between it and the old system
→ move the users over, then pick the next piece

It's less exciting than a fresh start. It's also how version one stays smaller than everyone wants, and how you learn what the new system really needs before you've built all of it.

Enterprise IT and product leads: which piece of your old system would you replace first?"""))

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
        t += " (Hindi VO pending, music cut)"
    elif p.get("reel"):
        t += " (English VO pending, music cut)"
    if p["src"]:
        t += " – CHECK: " + ", ".join(sorted({CHECK_LABEL[s] for s in p["src"]}))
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
        brief = [f"Research: {p['research']} (see {FOLDER}/research.md). Formula/hook: {p['hook']}." + (f" Plan role: {p['role']}." if p.get('role') else "")]
        if p.get("reel"):
            r = REELS[p["reel"]]
            brief.append(f"REEL {p['reel']} · hook {r['hook']} scored {r['hook_score']} (hookscore.py) · 6 frames, 1080x1920, English on-screen text · music: original '{r['music']}' bed from _system/music.py.")
            brief.append(VO_NOTE)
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
                  "- Voiceover not generated this run: Bloom balance was 0.21 credits on 2026-12-04, and no other TTS is reachable from the cloud run.", "",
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
