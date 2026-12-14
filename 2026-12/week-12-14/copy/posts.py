#!/usr/bin/env python3
"""Single source for the week of 2026-12-14 (W51): copy, slides and PostDesk fields.

    python3 posts.py            # writes ../week.json, copy/*.txt and ../postdesk.json
"""
import json
from pathlib import Path

WEEK = "2026-12-14"
W = "W51"
CAMPAIGN = f"Week of {WEEK}"
HERE = Path(__file__).resolve().parent
FOLDER = "2026-12/week-12-14"
RAW = f"https://raw.githubusercontent.com/softneartechnologies/social-assets-softnear/main/{FOLDER}"
DAYS = {"mon": "2026-12-14", "tue": "2026-12-15", "wed": "2026-12-16", "thu": "2026-12-17",
        "fri": "2026-12-18", "sat": "2026-12-19", "sun": "2026-12-20"}
TIME = {"linkedin": ("13:30", "10:30"), "linkedin_personal": ("18:30", "18:30"), "instagram": ("19:30", "19:30"),
        "facebook": ("18:30", "11:00"), "threads": ("12:30", "12:30")}
PAGES = {"S1": "/services/web-development", "S2": "/services/mobile-app-development", "S8": "/services/ai-development",
         "S9": "/services/ui-ux-design", "S10": "/digital-marketing/white-label-seo", "S13": "/hire"}
VO_NOTE = ("VOICEOVER BUILT 14 Dec 2026 with a local synthetic voice (Kokoro TTS: Hindi 'hm_omega', English 'am_michael'), "
           "ducked under the original music bed, whoosh on every card (_system/build_vo.py). Instagram/Facebook = reel-hi.mp4, LinkedIn = reel-en.mp4. "
           "Listen once before approving. A human recording of the same script (script.md) will likely do better: the team's own recorded reel outperformed ours.")


def utm(platform, s, i):
    src = {"linkedin_personal": "linkedin"}.get(platform, platform)
    return f"https://softnear.com{PAGES.get(s, '/services')}?utm_source={src}&utm_medium=social&utm_campaign={WEEK}-{s}-{i}"


# ---------------------------------------------------------------- sources (CHECK facts)
SRC = {
    "rbi": "RBI draft directions, 23 Nov 2026: additional safeguards for electronic banking transactions (emergency stop switch for customer-initiated outgoing debits; customised transaction and beneficiary limits; overall daily limit across digital channels; channel and time restrictions; digital channels disabled by default for new customers; trusted person mechanism for selected high-value transfers; wider definition of bank negligence). Comments till 14 Dec 2026. Proposed effective 1 Jul 2027 (negligence provisions 1 Jan 2027). DRAFT, not final. Via https://newsonair.gov.in/rbi-proposes-additional-safeguards-for-electronic-banking-transactions-to-protect-customers-from-digital-fraud/ and https://www.barristery.in/2026/11/rbi-digital-payment-rules-2026-proposed.html",
    "shopify": "Shopify script tag deprecation (official): storefront script tags stop running on 1 March 2027; no script tags can be created or updated after 1 Oct 2026; order status page script tags stopped 26 Aug 2026. Replace with theme app extensions / web pixels. https://shopify.dev/docs/apps/build/online-store/script-tag-deprecation",
    "audit": "Shopify Community post, 20 Nov 2026, by an app developer (discloses they sell a checker): of 1,495 live stores scanned, 53.4% (798) still fired leftover script code from inactive apps. Vendor data, directional. https://community.shopify.com/t/719625",
    "nursery": "Delhi DoE circular, 20 Nov 2026: nursery/entry-level admissions 2027-28 in private unaided schools, forms 1-28 Dec 2026, first list 20 Jan 2027 (EWS/DG seats run a separate process, same window). Via https://www.edutribe.in/blog/delhi-nursery-admissions-2027-28-schedule-parent-guide and https://school.careers360.com/articles/delhi-ews-nursery-admission-2027-28",
}
CHECK_LABEL = {"rbi": "RBI draft 23 Nov, comments 14 Dec, 1 Jul 2027", "shopify": "Shopify script tags 1 Mar 2027",
               "audit": "53.4% vendor audit", "nursery": "Delhi nursery forms 1-28 Dec, list 20 Jan"}

# ---------------------------------------------------------------- reels (shared by IG / FB / LI)
REELS = {
    "reel-scripts": dict(pair=("S11", "I8"), music="drive", hook="#2 Negative Command", hook_score="92.6 STRONG", keyword="CLEANUP", src=["shopify", "audit"], frames=[
        ({"kind": "statement", "eyebrow": "Shopify store owners", "title": "Stop adding apps. ==Delete what the old ones left.==", "sub": "Uninstalled apps can leave code behind."},
         "Stop adding Shopify apps. First, delete the code the old ones left behind.",
         "नए Shopify ऐप्स जोड़ना बंद करो। पहले पुराने ऐप्स का छोड़ा हुआ कोड हटाओ।"),
        ({"kind": "statement", "eyebrow": "1 March 2027", "title": "Storefront script tags ==stop running.==", "sub": "From Shopify's own deprecation notice."},
         "On the first of March 2027, Shopify stops running script tags on storefronts. Anything still loading that way stops working.",
         "1 मार्च 2027 से Shopify स्टोरफ़्रंट पर script tags चलना बंद कर देगा। जो कुछ उस तरीके से लोड हो रहा है, वो काम करना बंद कर देगा।"),
        ({"kind": "stat", "eyebrow": "One audit, November 2026", "big": "53%", "title": "of stores still load ==leftover app code==", "body": "1,495 stores, scanned by an app developer."},
         "One audit of about fifteen hundred stores found more than half still load code from apps they no longer use.",
         "करीब पंद्रह सौ स्टोर्स के एक ऑडिट में आधे से ज़्यादा स्टोर अब भी उन ऐप्स का कोड लोड कर रहे थे, जो वो इस्तेमाल ही नहीं करते।"),
        ({"kind": "statement", "eyebrow": "Step 1", "title": "List every app, ==live or deleted.==", "sub": "Then find the code each one added to your theme."},
         "Step one: list every app you've installed, live or deleted, and find the code each one added to your theme.",
         "पहला: हर ऐप की लिस्ट बनाओ, चालू या डिलीट किया हुआ, और देखो किसने थीम में क्या कोड डाला।"),
        ({"kind": "statement", "eyebrow": "Step 2", "title": "Remove the dead code. ==Move the rest.==", "sub": "To theme app extensions and web pixels."},
         "Step two: remove what's dead, and move what you still need to theme app extensions or web pixels. Less code to load, and nothing left to break in March.",
         "दूसरा: जो बेकार है उसे हटाओ, और जो चाहिए उसे theme app extensions या web pixels पर ले जाओ। कम कोड लोड होगा, और मार्च में कुछ नहीं टूटेगा।"),
        ({"kind": "cta", "eyebrow": "Shopify development", "title": "Comment ==CLEANUP==", "body": "Free 20-minute call on your store's leftover code.", "button": "Comment CLEANUP"},
         "Comment CLEANUP. At Softnear, we clean up Shopify stores before the deadline does it for you.",
         "कमेंट करो CLEANUP। Softnear में हम आपका Shopify स्टोर डेडलाइन से पहले साफ़ करते हैं।"),
    ]),
    "reel-shop": dict(pair=("S5", "I8"), music="warm", hook="#13 Before And After", hook_score="81.6 STRONG", keyword="WEBSITE", src=[], frames=[
        ({"kind": "statement", "eyebrow": "Shop owners", "title": "Before: holiday hours ==on a paper notice.==", "sub": "After: on Google and on your website."},
         "Before: your Christmas and New Year hours on a paper notice on the shutter. After: on Google and on your website.",
         "पहले: क्रिसमस और न्यू ईयर की टाइमिंग, शटर पर चिपका एक काग़ज़। अब: गूगल पर और आपकी वेबसाइट पर।"),
        ({"kind": "statement", "eyebrow": "Before they walk in", "title": "Customers check ==online first.==", "sub": "Open today? Offer on? In stock?"},
         "Before anyone walks in, they check online. Are you open today? Is the offer on? Is it in stock?",
         "दुकान आने से पहले लोग ऑनलाइन चेक करते हैं। आज खुला है? ऑफ़र चल रहा है? माल है?"),
        ({"kind": "statement", "eyebrow": "Fix 1", "title": "This week's hours, ==on the home page.==", "sub": "The same as your Google profile."},
         "Fix one: this week's hours on your home page, the same as on your Google profile.",
         "पहला: इस हफ़्ते की टाइमिंग होम पेज पर, और वही गूगल प्रोफ़ाइल पर।"),
        ({"kind": "statement", "eyebrow": "Fix 2", "title": "The offer, ==with a WhatsApp button.==", "sub": "\"Is this in stock?\" in one tap."},
         "Fix two: the offer, with a WhatsApp button, so is this in stock is one tap away.",
         "दूसरा: ऑफ़र के साथ WhatsApp बटन, ताकि 'ये है क्या?' एक टैप में पूछ सकें।"),
        ({"kind": "statement", "eyebrow": "Fix 3", "title": "Map, phone, parking. ==One screen.==", "sub": "Fast on a phone, on mobile data."},
         "Fix three: map, phone number and parking on one screen, fast on a phone.",
         "तीसरा: मैप, फ़ोन नंबर और पार्किंग, एक ही स्क्रीन पर, फ़ोन पर फटाफट खुले।"),
        ({"kind": "cta", "eyebrow": "Website designing", "title": "Comment ==WEBSITE==", "body": "Free 20-minute call on your shop's website.", "button": "Comment WEBSITE"},
         "Comment WEBSITE. At Softnear, we design shop websites customers check before they visit.",
         "कमेंट करो WEBSITE। Softnear में हम ऐसी वेबसाइट बनाते हैं, जो कस्टमर दुकान आने से पहले देखें।"),
    ]),
    "reel-switch": dict(pair=("S9", "I1"), music="drive", hook="#18 Cold Open Demo", hook_score="75.1 STRONG", keyword="SWITCH", src=["rbi"], frames=[
        ({"kind": "statement", "eyebrow": "Banks & payment apps", "title": "Your customer panics at 11 pm. ==Can they find the stop switch?==", "sub": "RBI's draft wants one in every app."},
         "Bank apps: your customer panics at 11 pm. Can they find the stop switch?",
         "बैंक ऐप्स: रात 11 बजे आपका कस्टमर घबराया हुआ है। क्या उसे स्टॉप स्विच मिलेगा?"),
        ({"kind": "list", "eyebrow": "RBI draft, 23 Nov 2026", "title": "Safeguards the ==customer controls==",
          "items": [{"text": "Emergency stop switch for outgoing payments"}, {"text": "Limits the customer sets"}, {"text": "Digital channels off by default for new customers"}], "highlight": 0},
         "RBI's draft from the 23rd of November proposes an emergency stop switch, limits customers set themselves, and digital channels off by default for new customers.",
         "RBI के 23 नवंबर के ड्राफ़्ट में है: इमरजेंसी स्टॉप स्विच, कस्टमर की अपनी लिमिट, और नए कस्टमर के लिए डिजिटल चैनल शुरू में बंद।"),
        ({"kind": "statement", "eyebrow": "The design problem", "title": "A switch nobody finds ==isn't a safeguard.==", "sub": "Two taps from the home screen. Not five menus deep."},
         "A switch nobody can find isn't a safeguard. Put it two taps from the home screen, not five menus deep.",
         "जो स्विच मिले ही नहीं, वो सेफ़्टी नहीं है। होम स्क्रीन से दो टैप में, पांच मेन्यू के अंदर नहीं।"),
        ({"kind": "statement", "eyebrow": "Limits", "title": "Set a limit ==in plain words.==", "sub": "\"How much can leave my account today?\""},
         "Limits in plain words. The customer should see how much can leave their account today, and change it in one place.",
         "लिमिट आसान भाषा में। कस्टमर देख सके कि आज अकाउंट से कितना पैसा जा सकता है, और एक ही जगह बदल सके।"),
        ({"kind": "statement", "eyebrow": "Proposed from July 2027", "title": "Design it now. ==Test it with real customers.==", "sub": "It's a draft. The screens take longer than the rule."},
         "It's a draft, proposed from July 2027. Design it now, and test it with real customers, including the ones who panic.",
         "ये अभी ड्राफ़्ट है, जुलाई 2027 से प्रस्तावित। डिज़ाइन अभी करो, और असली कस्टमर्स के साथ टेस्ट करो, घबराए हुए कस्टमर के साथ भी।"),
        ({"kind": "cta", "eyebrow": "UI/UX for banking apps", "title": "Comment ==SWITCH==", "body": "Free 20-minute call on your app's safety screens.", "button": "Comment SWITCH"},
         "Comment SWITCH. At Softnear, we design banking screens customers can use in a panic.",
         "कमेंट करो SWITCH। Softnear में हम ऐसी बैंकिंग स्क्रीन डिज़ाइन करते हैं, जो घबराहट में भी इस्तेमाल हो सकें।"),
    ]),
    "reel-nursery": dict(pair=("S5", "I2"), music="uplift", hook="#11 Numbered With A Favourite", hook_score="55.6 OK", keyword="NURSERY", src=["nursery"], frames=[
        ({"kind": "statement", "eyebrow": "Preschools & schools", "title": "3 things parents check on your website. ==Number 3 decides the visit.==", "sub": "Delhi nursery forms close on 28 December."},
         "Three things parents check on your preschool website. Number three decides whether they visit.",
         "पेरेंट्स आपकी प्रीस्कूल वेबसाइट पर तीन चीज़ें देखते हैं। तीसरी तय करती है कि वो विज़िट करेंगे या नहीं।"),
        ({"kind": "statement", "eyebrow": "Delhi nursery admissions", "title": "Forms close ==28 December.==", "sub": "First list on 20 January 2027 (DoE)."},
         "In Delhi, nursery forms for next year close on the twenty-eighth of December. Parents are comparing schools on their phones right now.",
         "दिल्ली में नर्सरी फ़ॉर्म 28 दिसंबर तक हैं। पेरेंट्स अभी फ़ोन पर स्कूल कंपेयर कर रहे हैं।"),
        ({"kind": "statement", "eyebrow": "1", "title": "Dates and documents, ==not in a PDF.==", "sub": "Readable on a phone."},
         "One: admission dates and the document list on the page itself, not inside a PDF.",
         "एक: एडमिशन की तारीख़ें और डॉक्यूमेंट लिस्ट पेज पर ही, PDF के अंदर नहीं।"),
        ({"kind": "statement", "eyebrow": "2", "title": "Real photos ==of real classrooms.==", "sub": "Not stock photos of somebody else's kids."},
         "Two: real photos of your classrooms, not stock photos.",
         "दो: आपकी असली क्लासरूम की फ़ोटो, स्टॉक फ़ोटो नहीं।"),
        ({"kind": "statement", "eyebrow": "3", "title": "A visit button ==that works.==", "sub": "Pick a slot, or WhatsApp the office."},
         "Three: a visit button that works. Pick a slot, or message the office on WhatsApp. That's the one that decides the visit.",
         "तीन: विज़िट का बटन जो सच में काम करे। स्लॉट चुनो या ऑफ़िस को WhatsApp करो। यही तय करता है कि पेरेंट्स आएंगे।"),
        ({"kind": "cta", "eyebrow": "Website designing", "title": "Comment ==NURSERY==", "body": "Free 20-minute call on your admission page.", "button": "Comment NURSERY"},
         "Comment NURSERY. At Softnear, we design school websites parents can use on a phone.",
         "कमेंट करो NURSERY। Softnear में हम ऐसी स्कूल वेबसाइट बनाते हैं, जो पेरेंट्स फ़ोन पर आसानी से इस्तेमाल करें।"),
    ]),
}

# ---------------------------------------------------------------- posts
P = []
add = P.append

# ======================= LinkedIn company (linkedin) =======================
add(dict(id="li-mon-switch", day="mon", platform="linkedin", type="post", pair=("S9", "I1"), pillar="Buyer pain + fix",
    hook="F1 Platform Risk Anaphora", angle="RBI draft: where does the stop switch go in your app", keyword="SWITCH", lang="english", src=["rbi"],
    research="T1, R1, R4", role="proven", hashtags=["#banking", "#UXdesign"],
    content="""Comments on RBI's draft digital-fraud safeguards close today, 14 December.

The draft, published on 23 November, proposes an emergency stop switch for outgoing debits, limits customers set themselves, an overall daily limit, channel and time restrictions, digital channels switched off by default for new customers, and a trusted person for some high-value transfers. Most of it is proposed from 1 July 2027. It's still a draft.

The rule will get written in Mumbai. The hard part will get decided on a 6-inch screen.

If the stop switch sits five menus deep, a panicking customer won't find it at 11 pm.
If limits are shown as codes and toggles, nobody will set them.
If "off by default" has no clear way to switch on, the support queue fills up instead.

What we'd start on in January, before the final rules:

→ put the switch two taps from the home screen, with one plain sentence on what it stops
→ show limits as "how much can leave my account today", editable in one place
→ test both with real customers under time pressure, not only with the product team

Bank and fintech product heads: where would the stop switch sit in your app today?

P.S. DM us SWITCH for a free 20-minute call on your app's safety screens. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Banks & payment apps", "title": "RBI's draft wants a stop switch. ==Can your customer find it?==",
             "sub": "Comments close 14 December. Proposed from 1 July 2027.", "chips": ["Stop switch", "Own limits", "?Off by default"]}]))

add(dict(id="li-tue-rooms", day="tue", platform="linkedin", type="post", pair=("S7", "I6"), pillar="Buyer pain + fix",
    hook="F17 Controlled A/B Anecdote (thought experiment)", angle="New Year peak: one room, three booking sites, one sync", keyword="ROOMS", lang="english", src=[],
    research="T5, R1, R4", role="proven", hashtags=["#hospitality", "#hoteltech"],
    content="""Two homestays, same hill station, same number of rooms, same New Year rate.

Both sell their rooms on their own website and on two booking sites.

Homestay A updates availability by hand. Someone checks the booking sites in the morning and blocks the rooms that sold overnight.

Homestay B has its booking engine, its property management system and the channel manager talking to each other through APIs. A room sold anywhere disappears everywhere within a minute or two.

For eleven months of the year, you can't tell them apart.

Then comes the last week of December. Bookings arrive at midnight, from three places, for the same few rooms. Homestay A finds out on 31 December that two families have the same room. One of them is standing at reception.

Homestay B has a quiet New Year.

The difference is whether the systems are connected. What we'd check before Christmas:

→ does every channel update from one source of availability?
→ what happens when a sync fails? Does anyone get an alert?
→ are rates and cancellation terms the same on every channel?

Hotel and homestay owners: how do you find out about a double booking today?

P.S. DM us ROOMS for a free 20-minute call on your booking integrations. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Hotels & homestays", "title": "One room. Three booking sites. ==One source of truth.==",
             "sub": "New Year week is double-booking week.", "chips": ["Booking engine", "Channel manager", "?Sync alerts"]}]))

add(dict(id="li-wed-nursery", day="wed", platform="linkedin", type="post", pair=("S5", "I2"), pillar="Buyer pain + fix",
    hook="F2 R.I.P. Category Obituary", angle="R.I.P. the admission PDF: nursery forms close 28 Dec", keyword="NURSERY", lang="english", src=["nursery"],
    research="T3, R1, R2", role="proven", hashtags=["#education", "#schools"],
    content="""R.I.P. the admission PDF.

It served schools well. Dates, fees, documents and the points system, all in one file the office could email around.

It stopped working the day parents started choosing schools on their phones.

Delhi's nursery admission window for 2027-28 opened on 1 December and closes on 28 December, with the first list due on 20 January, per the Directorate of Education's circular. This fortnight, parents are opening school websites one after another, usually at night, usually on a phone.

What they're looking for, in order:

1. The dates and the document list, readable without downloading anything
2. Real photos of real classrooms
3. A way to book a visit or message the office

A pinch-to-zoom PDF loses at step 1. Stock photos lose at step 2. A "contact us" page with a landline loses at step 3.

None of this needs a new website. It needs one admission page designed for a parent on a phone, live before the forms close.

Principals and school owners: which question does your office answer most often during admissions?

P.S. DM us NURSERY for a free 20-minute call on your admission page. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Preschools & schools", "title": "R.I.P. ==the admission PDF.==",
             "sub": "Delhi nursery forms close 28 December. Parents compare on phones.", "chips": ["Dates on the page", "Real photos", "?Book a visit"]}]))

add(dict(id="li-thu-shop", day="thu", platform="linkedin", type="post", pair=("S5", "I8"), pillar="Buyer pain + fix",
    hook="F20 Diverging-Curves Close", angle="two shops on one street: holiday hours online", keyword="WEBSITE", lang="english", src=[],
    research="T4, R1, R2", role="proven", hashtags=["#retail", "#smallbusiness"],
    content="""Two shops on the same street, selling the same things, open the same hours.

One has a website that shows this week's hours, today's offer and a WhatsApp button. The other has a paper notice taped to the shutter.

In June, the difference is small. In the last two weeks of December, it isn't.

Hours change around Christmas and New Year. Sales start and end. People check before they leave home: are you open today, is the offer still on, do you have it in stock? The shop that answers online gets the visit. The other one gets a closed-door guess.

That gap grows every season the second shop waits, because the first one keeps collecting the searches, the reviews and the WhatsApp contacts.

For a shop website, the useful part is small:

→ this week's hours on the home page, matching the Google profile
→ the current offer, with a WhatsApp button next to it
→ map, phone and parking on one screen that loads fast on mobile data

Retail and shop owners: what do customers ask you most before they visit?

P.S. DM us WEBSITE for a free 20-minute call on your shop's website. Link in the first comment.""",
    slides=[{"kind": "headline", "eyebrow": "Shop owners", "title": "Holiday hours on the shutter? ==Put them online.==",
             "sub": "Customers check before they leave home.", "chips": ["This week's hours", "Today's offer", "?WhatsApp button"]}]))

add(dict(id="li-fri-scripts", day="fri", platform="linkedin", type="carousel", pair=("S11", "I8"), pillar="Offer",
    hook="F7 Odd-Precision Ledger", angle="leftover app code; script tags stop 1 Mar", keyword="CLEANUP", lang="english", src=["shopify", "audit"],
    research="T2, R1, R7", role="variation", hashtags=["#Shopify", "#ecommerce"],
    content="""53.4% of 1,495 Shopify stores in one recent scan still load code from apps they no longer use.

The scan was published on 20 November by an app developer, so treat it as one data point. It matches what we see when we open a theme that has been through a few years of apps: snippets, tracking tags and widgets nobody remembers installing.

Today that leftover code mostly costs speed. On 1 March 2027 it starts costing more. Shopify's deprecation notice says storefront script tags stop running on that date, and no new ones could be created or updated after 1 October 2026.

If a review widget, a tracking pixel or a delivery-date message still loads through a script tag, it will quietly stop working in March.

The clean-up is short and unglamorous:

1. List every app the store has ever installed, live or deleted
2. Find the code each one left in the theme and remove what's dead
3. Move what you still need to theme app extensions or web pixels, and test before Q1 sales start

The three slides show the plan.

D2C founders and e-commerce heads: when did someone last look at your theme code, not just the theme?

P.S. DM us CLEANUP for a free 20-minute call on your store's leftover code. Link in the first comment.""",
    slides=[{"kind": "stat", "eyebrow": "Shopify stores, Nov 2026 scan", "big": "53.4%", "title": "still load ==leftover app code==",
             "body": "1,495 stores, scanned by an app developer (one data point)."},
            {"kind": "headline", "eyebrow": "1 March 2027", "title": "Storefront script tags ==stop running.==",
             "sub": "Shopify's deprecation notice. No new script tags since 1 October.", "chips": ["Review widgets", "Tracking", "?Delivery messages"]},
            {"kind": "list", "eyebrow": "The clean-up", "title": "List. Remove. ==Move.==",
             "items": [{"text": "List every app, live or deleted"}, {"text": "Remove the code that's dead"},
                       {"text": "Move the rest to theme app extensions or web pixels"}], "highlight": 2}]))

add(dict(id="li-sat-proof", day="sat", platform="linkedin", type="post", pair=None, pillar="Proof and people",
    hook="F16 Status-Strip Humility", angle="what the first 72 hours with us look like", keyword="", lang="english", src=[],
    research="R7 (proof post, plain process), Section 5", role="proven", hashtags=["#outsourcing"],
    content="""We've been building software since 2018, for startups, agencies and enterprises in India, the USA, the UK and Europe. That sentence is on a lot of websites. In practice, it means the first 72 hours of working with us, which is the part nobody can fake.

Before anything else, an NDA. We sign it before you share a line of code or a document.

Every enquiry gets a reply within one business day.

If you're hiring dedicated developers, they're onboarded within 72 hours. And there's a 7-day risk-free trial, so the decision is made on real work, not on a CV.

None of this is impressive on its own. It's the boring part. But in our experience, the boring part is what clients remember when they decide whether to come back.

The 500+ mobile app projects and the 4.8 rating on Clutch are what people see. The first 72 hours, done the same way every time, are how they get built.

Founders and CTOs: what did your best outsourcing partner get right in the first week?""",
    slides=[{"kind": "stat", "eyebrow": "Since 2018", "big": "72 hrs", "title": "NDA first. Reply in ==one business day.==",
             "body": "Dedicated developers onboarded within 72 hours. 7-day risk-free trial."}]))

add(dict(id="li-sun-video", day="sun", platform="linkedin", type="reel", pair=("S11", "I8"), pillar="Offer",
    hook="#2 Negative Command", angle="video: delete old app code first", keyword="CLEANUP", lang="english", src=["shopify", "audit"],
    research="T2, R1, R7", role="variation", hashtags=["#Shopify"], reel="reel-scripts",
    content="""Stop adding Shopify apps for a week. Delete what the old ones left behind first.

Storefront script tags stop running on 1 March 2027, per Shopify's deprecation notice. One recent scan of 1,495 stores found that more than half still load code from apps they no longer use.

The fix takes two steps: list every app the store has installed, live or deleted, and remove the dead code. Then move what you still need to theme app extensions or web pixels.

The 30-second version is in the video.

Shopify store owners: how many apps has your store installed since launch?

P.S. DM us CLEANUP for a free 20-minute call. Link in the first comment."""))

# ======================= Instagram (instagram) =======================
add(dict(id="ig-mon-rooms", day="mon", platform="instagram", type="post", pair=("S7", "I6"), pillar="Buyer pain + fix",
    hook="#13 Before And After (static)", angle="EXPERIMENT Mon 19:30 single: one room sold twice", keyword="ROOMS", lang="hindi", src=[],
    research="T5, R3, R6 (experiment: Mon 19:30 with a single image instead of a carousel; slot kept)", role="experiment",
    hashtags=["#homestay", "#hotelbusiness", "#channelmanager", "#hotelsinindia"],
    content="""होमस्टे और होटल ओनर्स: 31 दिसंबर को एक ही रूम दो फ़ैमिली को बिक गया तो?

आपकी वेबसाइट, दो बुकिंग साइट्स, और सुबह कोई हाथ से रूम ब्लॉक करता है। रात 12 बजे दो बुकिंग आ गईं, एक ही रूम के लिए। पता चलता है 31 दिसंबर को, रिसेप्शन पर।

Softnear में हम आपका booking engine, PMS और channel manager API से जोड़ते हैं। एक जगह रूम बिका, बाकी सब जगह से हट गया।

Comment ROOMS करो, 20 मिनट की फ्री कॉल के लिए।""",
    slides=[{"kind": "headline", "eyebrow": "Hotels & homestays", "title": "One room. ==Sold twice.==",
             "sub": "New Year week is double-booking week. Connect your channels.", "chips": ["Your website", "Booking sites", "?One sync"]}]))

add(dict(id="ig-tue-reel-nursery", day="tue", platform="instagram", type="reel", pair=("S5", "I2"), pillar="Buyer pain + fix",
    hook="#11 Numbered With A Favourite", angle="3 things parents check, number 3 decides the visit", keyword="NURSERY", lang="hindi", src=["nursery"],
    research="T3, R2, R3", role="proven", hashtags=["#preschool", "#nurseryadmission", "#schoolwebsite", "#delhischools"], reel="reel-nursery",
    content="""प्रीस्कूल ओनर्स: दिल्ली में नर्सरी फ़ॉर्म 28 दिसंबर तक हैं।

पेरेंट्स अभी रात को फ़ोन पर एक के बाद एक preschool website खोल रहे हैं।

वो तीन चीज़ें देखते हैं: तारीख़ें और डॉक्यूमेंट्स (PDF में नहीं), असली क्लासरूम की फ़ोटो, और विज़िट बुक करने का बटन। तीसरी चीज़ तय करती है कि वो आएंगे या नहीं।

Comment NURSERY करो, Softnear के साथ 20 मिनट की फ्री कॉल के लिए।"""))

add(dict(id="ig-wed-reel-switch", day="wed", platform="instagram", type="reel", pair=("S9", "I1"), pillar="Buyer pain + fix",
    hook="#18 Cold Open Demo", angle="11 pm panic: find the stop switch", keyword="SWITCH", lang="hindi", src=["rbi"],
    research="T1, R2, R3", role="proven", hashtags=["#fintech", "#bankingapp", "#uxdesign", "#rbi"], reel="reel-switch",
    content="""बैंक ऐप टीम्स: RBI का ड्राफ़्ट हर ऐप में स्टॉप स्विच चाहता है।

23 नवंबर के इस ड्राफ़्ट में इमरजेंसी स्टॉप स्विच, कस्टमर की अपनी लिमिट, और नए कस्टमर के लिए डिजिटल चैनल शुरू में बंद रखने की बात है। ज़्यादातर नियम जुलाई 2027 से प्रस्तावित हैं।

नियम मुंबई में लिखे जाएंगे, पर असली काम ऐप की स्क्रीन पर होगा। रात 11 बजे घबराया हुआ कस्टमर वो स्विच ढूंढ पाएगा?

Comment SWITCH करो, आपके ऐप की सेफ़्टी स्क्रीन्स पर 20 मिनट की फ्री कॉल के लिए।"""))

add(dict(id="ig-thu-reel-scripts", day="thu", platform="instagram", type="reel", pair=("S11", "I8"), pillar="Buyer pain + fix",
    hook="#2 Negative Command", angle="delete old app code first", keyword="CLEANUP", lang="hindi", src=["shopify", "audit"],
    research="T2, R2, R3", role="proven", hashtags=["#shopify", "#shopifystore", "#ecommerceindia", "#d2cbrand"], reel="reel-scripts",
    content="""Shopify स्टोर ओनर्स: नया ऐप डालने से पहले, पुराने ऐप्स का छोड़ा हुआ कोड हटाओ।

Shopify के मुताबिक़ 1 मार्च 2027 से स्टोरफ़्रंट पर script tags चलना बंद हो जाएंगे। एक हालिया ऑडिट में आधे से ज़्यादा स्टोर अब भी उन ऐप्स का कोड लोड कर रहे थे, जो इस्तेमाल ही नहीं होते।

हर ऐप की लिस्ट बनाओ, बेकार कोड हटाओ, और ज़रूरी चीज़ें theme app extensions या web pixels पर ले जाओ।

Comment CLEANUP करो, Softnear के साथ 20 मिनट की फ्री कॉल के लिए।"""))

add(dict(id="ig-fri-reel-shop", day="fri", platform="instagram", type="reel", pair=("S5", "I8"), pillar="Buyer pain + fix",
    hook="#13 Before And After", angle="holiday hours: paper notice vs website", keyword="WEBSITE", lang="hindi", src=[],
    research="T4, R2, R3", role="proven", hashtags=["#smallbusinessindia", "#shopowner", "#websitedesign", "#localbusiness"], reel="reel-shop",
    content="""दुकान वालों के लिए: 24 दिसंबर से 1 जनवरी की टाइमिंग अब भी शटर पर काग़ज़ चिपकाकर बताते हो?

कस्टमर घर से निकलने से पहले ऑनलाइन चेक करता है। आज खुला है? ऑफ़र चल रहा है? माल है?

वेबसाइट पर तीन चीज़ें काफ़ी हैं: इस हफ़्ते की टाइमिंग (गूगल प्रोफ़ाइल जैसी ही), ऑफ़र के साथ WhatsApp बटन, और मैप, फ़ोन और पार्किंग एक स्क्रीन पर।

Comment WEBSITE करो, Softnear के साथ 20 मिनट की फ्री कॉल के लिए।"""))

add(dict(id="ig-sat-nursery", day="sat", platform="instagram", type="post", pair=("S5", "I2"), pillar="Offer",
    hook="offer (static)", angle="admission page live before 28 Dec, free estimate", keyword="NURSERY", lang="hindi", src=["nursery"],
    research="T3, R3 (Hindi caption keeps R5: the NURSERY reel ran in Hindi on IG Tue)", role="proven",
    hashtags=["#preschool", "#nurseryadmission", "#schoolwebsite"],
    content="""प्रीस्कूल ओनर्स: नर्सरी फ़ॉर्म 28 दिसंबर तक हैं। अभी भी समय है।

पूरी नई वेबसाइट की ज़रूरत नहीं। एक एडमिशन पेज चाहिए, जो फ़ोन पर ठीक से खुले: तारीख़ें, डॉक्यूमेंट लिस्ट, असली फ़ोटो, और विज़िट बुक करने का बटन।

Comment NURSERY करो, 20 मिनट की फ्री कॉल और फ्री cost और timeline estimate के लिए।""",
    slides=[{"kind": "headline", "eyebrow": "Preschools", "title": "One admission page. ==Live before 28 December.==",
             "sub": "Dates, documents, real photos, a visit button.", "chips": ["Dates", "Documents", "?Book a visit"]}]))

# ======================= Facebook (facebook) =======================
add(dict(id="fb-tue-reel-shop", day="tue", platform="facebook", type="reel", pair=("S5", "I8"), pillar="Buyer pain + fix",
    hook="#13 Before And After", angle="shops: holiday hours belong online", keyword="WEBSITE", lang="hindi", src=[],
    research="T4, R2", role="proven", hashtags=["#smallbusiness"], reel="reel-shop",
    content="""दुकान चलाते हैं? क्रिसमस और न्यू ईयर पर टाइमिंग बदलेगी, ऑफ़र आएंगे और जाएंगे।

कस्टमर आने से पहले फ़ोन पर देखता है कि आज खुला है या नहीं, ऑफ़र चल रहा है या नहीं। अगर आपकी वेबसाइट पर ये नहीं दिखता, तो वो उस दुकान पर जाता है जहां दिखता है।

हम छोटी दुकानों के लिए ऐसी वेबसाइट बनाते हैं जिसमें इस हफ़्ते की टाइमिंग, ऑफ़र के साथ WhatsApp बटन, और मैप-फ़ोन एक ही स्क्रीन पर हो।

आपके कस्टमर आने से पहले सबसे ज़्यादा क्या पूछते हैं? Comment WEBSITE करो, Softnear के साथ 20 मिनट की फ्री कॉल के लिए।"""))

add(dict(id="fb-wed-reel-scripts", day="wed", platform="facebook", type="reel", pair=("S11", "I8"), pillar="Buyer pain + fix",
    hook="#2 Negative Command", angle="Shopify sellers: old app code stops 1 March", keyword="CLEANUP", lang="hindi", src=["shopify"],
    research="T2, R2", role="proven", hashtags=["#shopify"], reel="reel-scripts",
    content="""Shopify पर स्टोर चलाते हैं? पिछले कुछ सालों में कितने ऐप्स डाले और हटाए?

हटाए गए ऐप्स अक्सर थीम में अपना कोड छोड़ जाते हैं। वो स्टोर को धीमा करता है, और Shopify के मुताबिक़ 1 मार्च 2027 से स्टोरफ़्रंट पर script tags चलने बंद हो जाएंगे। तो जो रिव्यू विजेट या ट्रैकिंग उस तरीके से चल रही है, वो चुपचाप बंद हो जाएगी।

हम ये कोड साफ़ करते हैं, और ज़रूरी चीज़ें नए तरीके पर ले जाते हैं, Q1 सेल से पहले।

Comment CLEANUP करो, Softnear के साथ 20 मिनट की फ्री कॉल के लिए।"""))

add(dict(id="fb-thu-reel-nursery", day="thu", platform="facebook", type="reel", pair=("S5", "I2"), pillar="Buyer pain + fix",
    hook="#11 Numbered With A Favourite", angle="preschools: admission page for phones", keyword="NURSERY", lang="hindi", src=["nursery"],
    research="T3, R2", role="proven", hashtags=["#preschool"], reel="reel-nursery",
    content="""प्रीस्कूल या स्कूल चलाते हैं? दिल्ली में नर्सरी एडमिशन के फ़ॉर्म 28 दिसंबर तक हैं, और पहली लिस्ट 20 जनवरी को आएगी।

पेरेंट्स इन दिनों रात को फ़ोन पर स्कूल की वेबसाइट देखते हैं। तारीख़ें PDF में छिपी हों, फ़ोटो स्टॉक वाली हों, या विज़िट बुक करने का कोई तरीका न हो, तो वो अगली वेबसाइट खोल लेते हैं।

Comment NURSERY करो, Softnear के साथ 20 मिनट की फ्री कॉल के लिए।"""))

add(dict(id="fb-fri-rooms", day="fri", platform="facebook", type="post", pair=("S7", "I6"), pillar="Buyer pain + fix",
    hook="plain-language peak-week risk", angle="homestays: one room sold twice on New Year", keyword="ROOMS", lang="english", src=[],
    research="T5, R1", role="proven", hashtags=["#homestay", "#hotel"],
    content="""Running a homestay, guest house or small hotel? Next week is New Year week.

If you sell rooms on your own website and on one or two booking sites, and someone blocks sold rooms by hand every morning, there's a real chance one room gets sold twice overnight. You find out when both families arrive.

The fix is to connect your booking engine and your channel manager, so a room sold in one place disappears from all the others within minutes, and you get an alert if the sync ever stops.

Has a double booking ever happened to you? Comment ROOMS for a free 20-minute call with Softnear.""",
    slides=[{"kind": "headline", "eyebrow": "Homestays & small hotels", "title": "Sold online. ==Gone everywhere.==",
             "sub": "Connect your booking channels before New Year week.", "chips": ["Website", "Booking sites", "?Sync alert"]}]))

add(dict(id="fb-sat-switch", day="sat", platform="facebook", type="post", pair=("S9", "I1"), pillar="Buyer pain + fix",
    hook="plain-language question", angle="co-op banks and NBFC apps: stop switch customers can find", keyword="SWITCH", lang="english", src=["rbi"],
    research="T1, R1", role="proven", hashtags=["#banking", "#fintech"],
    content="""Running a co-operative bank, a small finance bank or a payments app?

RBI's draft of 23 November proposes an emergency stop switch for outgoing payments, daily limits customers set themselves, and digital channels switched off by default for new customers. Most of it is proposed from July 2027. It's still a draft.

But the screens take longer than the rule. A stop switch only helps if a scared customer can find it in five seconds, at night, on an old Android phone.

Where is it in your app today? Comment SWITCH and we'll set up a free 20-minute call with Softnear on your app's safety screens.""",
    slides=[{"kind": "headline", "eyebrow": "Bank & payment apps", "title": "A stop switch ==they can find in a panic.==",
             "sub": "RBI's draft, 23 November 2026. Proposed from July 2027.", "chips": ["Stop switch", "Own limits", "?2 taps away"]}]))

add(dict(id="fb-sun-shop", day="sun", platform="facebook", type="post", pair=("S5", "I8"), pillar="Offer",
    hook="offer", angle="shop website before New Year, free estimate", keyword="WEBSITE", lang="hindi", src=[],
    research="T4, R2 (Hindi caption: R5, the WEBSITE reel ran in Hindi on FB Tue)", role="proven", hashtags=["#smallbusiness", "#localbusiness"],
    content="""दुकान वालों के लिए: न्यू ईयर से पहले अपनी दुकान की वेबसाइट बनवानी है, या पुरानी ठीक करवानी है?

हम ऐसी वेबसाइट डिज़ाइन करते हैं जो फ़ोन पर जल्दी खुले, गूगल प्रोफ़ाइल जैसी ही टाइमिंग दिखाए, और हर ऑफ़र के साथ WhatsApp बटन दे।

Comment WEBSITE करो, Softnear के साथ 20 मिनट की फ्री कॉल और फ्री cost और timeline estimate के लिए।

आपकी दुकान किस चीज़ की है?""",
    slides=[{"kind": "headline", "eyebrow": "Shop owners", "title": "Your shop, ==open online too.==",
             "sub": "Hours, offers and a WhatsApp button. Fast on a phone.", "chips": ["Hours", "Offers", "?WhatsApp"]}]))

# ======================= Threads (threads) =======================
add(dict(id="th-mon-scripts", day="mon", platform="threads", type="post", pair=("S11", "I8"), pillar="Opinion",
    hook="question", angle="how many apps has your store installed since launch", keyword="", lang="english", src=["shopify"],
    research="T2, R9", role="", hashtags=["#Shopify"],
    content="""Shopify store owners, honest count: how many apps has your store installed since launch? Not live today. Ever.

Here's why it matters. Shopify says storefront script tags stop running on 1 March 2027, and plenty of old app code still loads that way, years after you clicked "uninstall".

If one thing quietly stopped that day, which would hurt you most: reviews, the Meta pixel, or the delivery-date message?"""))

add(dict(id="th-tue-switch", day="tue", platform="threads", type="post", pair=("S9", "I1"), pillar="Opinion",
    hook="question", angle="would you use a stop switch in your bank app", keyword="", lang="english", src=["rbi"],
    research="T1, R9", role="", hashtags=["#fintech"],
    content="""RBI's draft wants bank apps to carry an emergency stop switch that blocks outgoing payments, plus daily limits you set yourself.

Comments closed yesterday, 14 December. Most of it is proposed from 1 July 2027.

Question for everyone, not just bankers. Would you actually set a ₹ limit in your own banking app? Or would it annoy you the first time rent was due?"""))

add(dict(id="th-wed-rooms", day="wed", platform="threads", type="post", pair=("S7", "I6"), pillar="Opinion",
    hook="question", angle="how do you find out about a double booking", keyword="", lang="english", src=[],
    research="T5, R9", role="", hashtags=["#hospitality"],
    content="""Hotel and homestay owners: New Year week is when one room gets sold twice, on two booking sites, at 12:40 am.

You'll find out one of three ways. An alert from your channel manager. Your own check of every booking site at 8 am with chai. Or a second family standing at your reception on 31 December.

Which one is yours?""",
    slides=[{"kind": "statement", "eyebrow": "New Year week", "title": "One room. ==Two bookings.==", "sub": "How would you find out?"}]))

add(dict(id="th-thu-freeze", day="thu", platform="threads", type="post", pair=None, pillar="Opinion",
    hook="question", angle="the question customers asked most in 2026", keyword="", lang="english", src=[],
    research="R9 (year-end question; kept apart from LP Wed freeze idea)", role="", hashtags=["#smallbusiness"],
    content="""Quick one before the year closes, for founders and shop owners.

What's the one question your customers asked you most in 2026? Not the nice one. The one you typed out 40 times a week on WhatsApp, at 10 pm, from your phone.

That question is usually the first thing worth fixing on your website or in your app. It's free research you've already paid for.

So what was yours?"""))

add(dict(id="th-fri-nursery", day="fri", platform="threads", type="post", pair=("S5", "I2"), pillar="Buyer pain + fix",
    hook="question + DM", angle="admission dates in a PDF or on the page", keyword="NURSERY", lang="english", src=["nursery"],
    research="T3, R9 (DM 1 of 2)", role="", hashtags=["#education"],
    content="""Delhi nursery admission forms close on 28 December. First list: 20 January.

So every night this week, parents are opening one preschool website after another on their phones, usually after the kids are asleep.

Preschool owners, quick check. Are your admission dates and document list on the page itself? Or are they inside a PDF you have to pinch and zoom?

If it's the PDF, we can fix that fast. DM us NURSERY."""))

add(dict(id="th-sat-shop", day="sat", platform="threads", type="post", pair=("S5", "I8"), pillar="Buyer pain + fix",
    hook="opinion + DM", angle="Christmas hours on the shutter vs online", keyword="WEBSITE", lang="english", src=[],
    research="T4, R9 (DM 2 of 2)", role="", hashtags=["#smallbusiness"],
    content="""Shop owners: your Christmas and New Year hours shouldn't live only on a paper notice taped to the shutter.

People check on Google before they leave home. Open today? Sale still on? Got it in size 8?

Put this week's hours and a WhatsApp button on your website, and match your Google profile. DM us WEBSITE if you'd like a hand.

What do customers ask you most before they visit?""",
    slides=[{"kind": "statement", "eyebrow": "Shop owners", "title": "Holiday hours: ==online, not on the shutter.==", "sub": "Customers check before they leave home."}]))

add(dict(id="th-sun-ai", day="sun", platform="threads", type="post", pair=None, pillar="Opinion",
    hook="question", angle="what you decided not to build in 2027", keyword="", lang="english", src=[],
    research="Section 5 (year-end scoping), R9 (brand position 2)", role="", hashtags=["#startups"],
    content="""Founders, it's 20 December. Most 2027 plans are written by now.

So here's the more useful question: what have you decided not to build next year?

We think that list matters as much as the roadmap. A feature you said no to in December can't eat your March, your budget or your team's weekends.

One thing you're cutting. Go."""))

# ======================= LinkedIn personal (linkedin_personal) =======================
add(dict(id="lp-mon-review", day="mon", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="F20 Diverging-Curves Close", angle="AI wrote it, AI reviewed it, a person approves it", keyword="", lang="english", src=[],
    research="T6, Section 5, R8 (brand position 3)", role="", hashtags=["#AI", "#softwareengineering"],
    content="""In the last two weeks, AI coding tools learned to open a browser and test the app they just changed, and AI reviewers started blocking merges on pull requests.

So a change can now be written by AI, tested by AI and reviewed by AI.

I think that's useful. I also think it moves the question a team has to answer. It used to be "who wrote this?" Now it's "who approved this, and do they understand it?"

Picture two teams using the same tools.

Team one lets the review step decide. Merges get faster every month. Nobody on the team can explain the payment flow any more, because nobody has had to read it.

Team two lets AI write, test and flag, but a named person approves every change that touches money, personal data or a promise to a customer. They're a bit slower in month one.

In month twelve, something breaks at 2 am. Team two fixes it in an hour, because someone has read the code. Team one starts by reading it for the first time.

AI belongs where a process repeats. Approving changes to the parts that commit your business isn't one of those processes.

CTOs and engineering leads: who approves an AI-written change in your team?""",
    slides=[{"kind": "statement", "eyebrow": "A note from our co-founder", "title": "AI wrote it. AI reviewed it. ==Who approved it?==",
             "sub": "A named person, for anything that touches money, data or a promise."}]))

add(dict(id="lp-tue-estimate", day="tue", platform="linkedin_personal", type="post", pair=("S1", "I5"), pillar="Conviction",
    hook="F2 R.I.P. Category Obituary", angle="R.I.P. the single-number estimate", keyword="", lang="english", src=[],
    research="Section 5 (estimates in December), R8 (positions 1, 2; P.S. service mention 1 of 2)", role="", hashtags=["#startups", "#projectmanagement"],
    content="""R.I.P. the single-number estimate.

"How long will it take?" "Twelve weeks."

It sounds confident. It's usually the least honest sentence in a software project, because it hides every assumption behind it.

December is when a lot of 2027 budgets get set, so a lot of these numbers are being given right now. What I'd rather see in an estimate, from us or from anyone:

→ a range, with what has to be true for the low end and what pushes it to the high end
→ the assumptions written down: which integrations exist, who provides content, how fast feedback comes back
→ what version one leaves out, on purpose
→ the first thing that will be finished and shown, and when

A range feels weaker in a meeting. It's much stronger in month three, when one assumption turns out to be wrong and everyone can see which one.

Most software projects don't fail on bad code. They fail on scope nobody wrote down, and a single number is the easiest place for it to hide.

Founders: what was the assumption that broke your last estimate?

P.S. If you're planning a web or app project for 2027, Softnear does a free cost and timeline estimate, with the assumptions written out. Link in the first comment."""))

add(dict(id="lp-wed-freeze", day="wed", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="F1 Platform Risk Anaphora", angle="holiday change freeze: ship small, not big, before Christmas", keyword="", lang="english", src=[],
    research="Section 5 (holiday change freeze), R8", role="", hashtags=["#softwaredevelopment", "#devops"],
    content="""The most dangerous deploy of the year is the one on the Friday before Christmas.

Not because the code is worse. Because everything around it is.

Half the people who'd notice a problem are on leave.
The person who wrote the feature is on a train.
Customers are using the product more than any other week.
And nobody wants to be the one who calls for a rollback at 9 pm on 24 December.

So every year, the rule I'd push for in December is simple. Small fixes ship. Big releases wait until January.

What that looks like in practice:

→ agree a freeze date for big changes, and say it out loud early
→ keep a short on-call list with names and phone numbers, not "the team"
→ every change that does ship has a rollback someone has actually tested
→ write down what's waiting, so January starts with a plan instead of a pile

It's not exciting. It's the reason the first week of January can be about new work, not apologies.

Engineering leads: when does your freeze start this year?""",
    slides=[{"kind": "statement", "eyebrow": "A note from our co-founder", "title": "Small fixes ship. ==Big releases wait for January.==",
             "sub": "The riskiest deploy of the year is the one before Christmas."}]))

add(dict(id="lp-thu-story", day="thu", platform="linkedin_personal", type="post", pair=None, pillar="Story",
    hook="F4 Time-Anchor (story slots)", angle="the first US/UK client who trusted an Indian team", keyword="", lang="english", src=[],
    research="Section 5 (founder-stories.md 'Stories wanted': first USA/UK client), R8", role="", hashtags=["#founders", "#outsourcing"], needs_story=True,
    content="""{{story: the year and the moment, in one line: e.g. the call or email when a client in the USA or UK said yes for the first time. No client names.}}

Softnear had been running since {{story: year, 2018 or later}}, and until then most of our work had come from {{story: where the earlier work came from}}.

What they were worried about: {{story: the client's real concern, in their words if you remember them: time zones, code quality, disappearing, IP}}.

What actually won it wasn't our portfolio. It was {{story: the specific thing that earned trust: an NDA before anything else, a reply within a day, a small paid trial, showing the developer, etc.}}.

What I learned from it, and still tell the team: {{story: the rule in one sentence}}.

Trust across borders is rarely won by a big promise. In my experience it's won by a small one, kept early.

Founders who work with clients in other countries: what earned you your first "yes"?"""))

add(dict(id="lp-fri-overlap", day="fri", platform="linkedin_personal", type="post", pair=("S13", "I5"), pillar="Conviction",
    hook="F17 Controlled A/B Anecdote (thought experiment)", angle="overlap hours and written handovers beat the time zone", keyword="", lang="english", src=[],
    research="Section 5 (time zones with US/UK/EU clients), R8 (position 4; P.S. service mention 2 of 2)", role="", hashtags=["#remotework", "#startups"],
    content="""The time zone is rarely the problem when you work with a team in another country. The handover is.

Imagine two companies in London, each hiring a developer in India.

Company one asks for "full UK hours". The developer works late every night, joins every meeting, and is tired by the second month. Questions still sit unanswered, because the person who could answer them has gone home.

Company two agrees on two hours of overlap a day and a written handover at both ends. Every evening the developer writes what they did, what's blocked and what they need. Every morning the London team answers before standup.

Company two ends up with a better-rested developer, fewer meetings, and decisions written down where everyone can find them.

What I'd set up with any team across time zones:

→ a fixed overlap window, kept short and protected
→ a written handover at the end of each day, on both sides
→ one person on each side who can say yes or no
→ a short trial first, so both sides see how it really works before anyone commits

Founders who work with remote developers: how many hours of overlap do you actually need?

P.S. If you need React, Node.js or Python developers, our 7-day risk-free trial details are in the first comment."""))

add(dict(id="lp-sat-noai", day="sat", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="F12 Permission Slip", angle="3 places I tell clients not to use AI", keyword="", lang="english", src=[],
    research="Section 5 (where not to use AI; 'Stories wanted' item as opinion), R8 (brand position 3)", role="", hashtags=["#AI"],
    content="""You don't need AI in every part of your product. You have my permission to leave it out.

We build AI features for clients, and some of the most useful conversations I have are about where not to put them.

Three places I'd usually say no:

→ anything that happens a few times a month. If a person does it in ten minutes, the AI version costs more to build and check than it will ever save
→ the final step of anything that commits the business: a price, a refund, a delivery date, a medical or legal answer. AI can draft it. A person sends it
→ a process nobody has written down yet. If the team can't explain the steps, the AI will just automate the confusion

Where I'd say yes: the work that repeats, all day, with the same shape every time. Reading a document and filling a form. Answering "where is my order?" from the tracking data. Sorting enquiries before a person replies.

AI belongs where a process repeats, not where a demo impresses.

Founders: where did you decide not to use AI, and was it the right call?"""))

add(dict(id="lp-sun-launch", day="sun", platform="linkedin_personal", type="post", pair=None, pillar="Conviction",
    hook="F10 Contrarian", angle="launch is the cheapest day in a product's life", keyword="", lang="english", src=[],
    research="Section 5 (after launch), R8", role="", hashtags=["#productmanagement"],
    content="""Launch day is the cheapest day in a software product's life.

Everything after it costs more: the bugs real users find, the operating system updates, the payment provider changing an API, the first security patch, the feature the biggest customer asks for in week three.

Yet most budgets I see are built as if launch were the finish line. Everything goes into version one, and nothing is left for the year after.

What I'd plan for any product launching in 2027:

→ a maintenance budget agreed before launch, not discovered after
→ someone who owns the product after go-live, by name
→ a short list of what gets checked every month: errors, speed, dependencies, backups
→ the first three months after launch planned as carefully as the three before it

A product that launches small and keeps improving usually beats one that launches big and then stands still.

Founders and product leads: what surprised you most in the first year after launch?"""))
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
        t += " (Hindi VO)"
    elif p.get("reel"):
        t += " (English VO)"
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
            media = [f"{RAW}/{p['reel']}/reel-{'hi' if p['platform'] in ('instagram', 'facebook') else 'en'}.mp4"]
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
        lines += ["", "## Files", "", "- `reel-hi.mp4` (Hindi VO, Instagram/Facebook) and `reel-en.mp4` (English VO, LinkedIn): voiced with music, built 14 Dec 2026. `reel.mp4` is the old music-only cut, do not use.",
                  "- Voice: Kokoro TTS run locally (Hindi hm_omega, English am_michael), clips in vo/hi and vo/en. To use a human or ElevenLabs voice instead, replace the clips and rerun the commands below.", "",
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
