"""Builds week.json and reel voice files for the week of 2026-12-21 (W52)."""
import json
from pathlib import Path
W = Path(__file__).resolve().parent.parent

def st(eyebrow, title, sub): return {"kind": "statement", "eyebrow": eyebrow, "title": title, "sub": sub}
def stat(eyebrow, big, title, body): return {"kind": "stat", "eyebrow": eyebrow, "big": big, "title": title, "body": body}
def cta(eyebrow, kw, body): return {"kind": "cta", "eyebrow": eyebrow, "title": f"Comment =={kw}==", "body": body, "button": f"Comment {kw}"}
def hl(eyebrow, title, sub, chips): return {"kind": "headline", "eyebrow": eyebrow, "title": title, "sub": sub, "chips": chips}
def lst(eyebrow, title, items, h): return {"kind": "list", "eyebrow": eyebrow, "title": title, "items": [{"text": t} for t in items], "highlight": h}

# reel id -> (music, [(slide, english VO, hindi VO)])
REELS = {
 "reel-store": ("drive", [
  (stat("Online store owners", "60%", "of stores were ==never recommended== by AI", "9,720 stores, 58,320 AI shopping queries (Recomaze study)."),
   "Sixty percent of stores were never recommended by AI. If you sell online, check yours tonight.",
   "साठ परसेंट स्टोर्स को AI ने कभी रिकमेंड नहीं किया। ऑनलाइन बेचते हो, तो आज रात अपना स्टोर चेक करो।"),
  (st("Christmas week", "Shoppers now ==ask AI== what to buy.", "Orders from AI channels grew 6.6x over BFCM (Shopify)."),
   "This Christmas, more shoppers ask AI what to buy. And the AI picks the store.",
   "इस क्रिसमस, कस्टमर AI से पूछ रहे हैं कि क्या खरीदें। और स्टोर AI चुनता है।"),
  (st("Who gets picked", "Not the biggest store. ==The clearest one.==", "Product data an AI can read and trust."),
   "It doesn't pick the biggest store. It picks the one whose product pages it can read.",
   "AI सबसे बड़ा स्टोर नहीं चुनता। वो स्टोर चुनता है जिसका प्रोडक्ट पेज वो पढ़ सके।"),
  (st("Fix 1", "Say what it is. ==Say who it's for.==", "Plain titles. Size, material, fit filled in."),
   "Fix one: a plain title that says what it is and who it's for, with size, material and fit filled in.",
   "पहला: सीधा टाइटल, क्या है और किसके लिए है। साइज़, मटीरियल और फिट, सब भरा हुआ।"),
  (st("Fix 2", "Say where it ==doesn't fit.==", "Honest use. A description on every photo."),
   "Fix two: say where it fits and where it doesn't, and describe every photo.",
   "दूसरा: बताइए ये कहां काम आता है और कहां नहीं। और हर फ़ोटो का डिस्क्रिप्शन लिखिए।"),
  (cta("E-commerce development", "PRODUCT", "Free 20-minute call on your product pages."),
   "Comment PRODUCT. At Softnear, we build store pages that people, and AI, can read.",
   "कमेंट करो PRODUCT। Softnear में हम ऐसे स्टोर पेज बनाते हैं जो कस्टमर भी समझें, और AI भी।"),
 ]),
 "reel-clinic": ("warm", [
  (st("Clinic owners", "Your website alone ==won't fill January's slots.==", "Yes, we build clinic websites. And we're saying it."),
   "Clinic owners: your website alone won't fill January's appointment slots. And we're the ones who build clinic websites.",
   "क्लिनिक ओनर्स, अकेली वेबसाइट से जनवरी के अपॉइंटमेंट नहीं भरेंगे। और ये हम कह रहे हैं, जो क्लिनिक की वेबसाइट बनाते हैं।"),
  (st("The net", "Your website is ==a net.==", "It catches nothing until it's in the water."),
   "Your website is a net. A net catches nothing until it's in the water.",
   "वेबसाइट मछली पकड़ने का जाल है। जाल कितना भी अच्छा हो, उसे पानी में डालना पड़ता है।"),
  (st("The water", "Ads. Google. ==Social media.==", "Money, time, effort. Run at least one."),
   "The water is in three places. Ads cost money, Google takes time, social media takes effort.",
   "पानी तीन जगह है: एड जहां पैसा लगता है, गूगल जहां टाइम लगता है, और सोशल मीडिया जहां मेहनत लगती है।"),
  (st("New Year check-up season", "Patients search ==on their phones.==", "Open when? Which doctor? Can I book?"),
   "This New Year, patients compare clinics on their phones. When are you open? Which doctor? Can I book?",
   "न्यू ईयर पर लोग हेल्थ चेकअप के लिए फ़ोन पर क्लिनिक ढूंढते हैं। कब खुला है? डॉक्टर कौन है? बुकिंग हो सकती है?"),
  (st("When they land", "Timings, doctor, ==a Book button.==", "That's when a visitor becomes a patient."),
   "When they land, show the timings, the doctor and a book button. That's when a visitor becomes a patient.",
   "जब वो वेबसाइट पर आएं, तो टाइमिंग दिखे, डॉक्टर दिखे, बुकिंग का बटन दिखे। तब वो पेशेंट बनते हैं।"),
  (cta("Website designing", "CLINIC", "Free 20-minute call on your clinic's website."),
   "Net and water, you need both. Comment CLINIC, and let's talk.",
   "जाल और पानी, दोनों चाहिए। कमेंट करो CLINIC, बात करते हैं।"),
 ]),
 "reel-driver": ("drive", [
  (st("Delivery businesses, 31 December", "A frozen driver app ==costs you every order.==", "New Year's Eve: the busiest delivery night of the year."),
   "Delivery owners: on 31 December, a frozen driver app costs you every order.",
   "डिलीवरी बिज़नेस वालों, इकतीस दिसंबर की रात अगर ड्राइवर ऐप अटका, तो हर ऑर्डर लेट।"),
  (stat("31 December 2025", "75 lakh", "orders in one night ==on two apps==", "Company-reported all-time high, 2 January 2026."),
   "Last New Year's Eve, two of India's biggest delivery apps delivered seventy-five lakh orders in one night.",
   "पिछली न्यू ईयर ईव पर, भारत के दो बड़े डिलीवरी ऐप्स ने एक रात में पचहत्तर लाख ऑर्डर डिलीवर किए।"),
  (st("Must-have 1", "Works ==without signal.==", "Orders sync when the phone is back online."),
   "Must-have one: the app keeps working without signal, and syncs when the phone is back online.",
   "पहला: नेटवर्क न हो तब भी ऐप चले, और नेटवर्क आते ही सब सिंक हो जाए।"),
  (st("Must-have 2", "Proof of delivery ==in one tap.==", "Photo, OTP or signature. No phone calls."),
   "Must-have two: proof of delivery in one tap. Photo, OTP or signature. No phone calls.",
   "दूसरा: डिलीवरी का सबूत एक टैप में। फ़ोटो, OTP या साइन। फ़ोन कॉल की ज़रूरत नहीं।"),
  (st("Must-have 3", "Drivers see ==today's earnings.==", "Clear pay, fewer calls to your office."),
   "Must-have three: drivers see what they earned today. Clear pay means fewer calls to your office.",
   "तीसरा: ड्राइवर को आज की कमाई साफ़ दिखे। पैसा साफ़ दिखे, तो ऑफ़िस में फ़ोन कम आते हैं।"),
  (cta("App development", "DRIVER", "Free cost and timeline estimate for your driver app."),
   "Comment DRIVER. At Softnear, we build driver apps that hold up on the busiest night.",
   "कमेंट करो DRIVER। Softnear में हम ऐसे ड्राइवर ऐप बनाते हैं जो सबसे बिज़ी रात में भी चलें।"),
 ]),
 "reel-agent": ("uplift", [
  (st("Fintech & lending teams", "Your AI agent needs ==an off switch.==", "Nobody tells you. And a person who approves."),
   "Nobody tells you this. Your AI agent needs an off switch. And a person who approves.",
   "ये कोई नहीं बताता। आपके AI एजेंट को एक ऑफ़ स्विच चाहिए। और एक इंसान जो अप्रूव करे।"),
  (stat("EY survey, December 2026", "99%", "of companies using agents ==hit an issue or near miss==", "1,754 senior leaders, last 12 months."),
   "In a new EY survey, ninety-nine percent of companies using AI agents had an issue or a near miss this year.",
   "EY के नए सर्वे में, AI एजेंट इस्तेमाल करने वाली निन्यानवे परसेंट कंपनियों में इस साल कोई गड़बड़ हुई, या होते-होते बची।"),
  (stat("Same survey", "6%", "can ==watch, stop and undo== their agents", "Yet 41% let agents approve big decisions."),
   "Only six percent can watch, stop and undo what their agents do. Yet forty-one percent let agents approve big decisions.",
   "सिर्फ़ छह परसेंट कंपनियां अपने एजेंट को देख, रोक और सुधार सकती हैं। फिर भी इकतालीस परसेंट बड़े फ़ैसले एजेंट से अप्रूव करवाती हैं।"),
  (st("Rule 1", "AI drafts. ==A person approves.==", "Refunds, limits, loan decisions: always a human."),
   "Rule one: the agent drafts, a person approves. Refunds, limits and loan decisions always go to a human.",
   "पहला नियम: एजेंट ड्राफ़्ट करे, इंसान अप्रूव करे। रिफ़ंड, लिमिट और लोन के फ़ैसले हमेशा इंसान के पास।"),
  (st("Rule 2", "One switch ==stops every agent.==", "Every action logged. Every action reversible."),
   "Rule two: one switch stops every agent, and every action is logged so you can undo it.",
   "दूसरा नियम: एक स्विच से हर एजेंट रुक जाए, और हर काम का लॉग हो, ताकि उसे वापस किया जा सके।"),
  (cta("AI automations", "AGENT", "Free 20-minute call on your AI agent's controls."),
   "Comment AGENT. At Softnear, we build AI agents with the brakes built in.",
   "कमेंट करो AGENT। Softnear में हम AI एजेंट बनाते हैं, ब्रेक के साथ।"),
 ]),
}

IMAGES = [
 ("li-mon-driver", "linkedin", [hl("Delivery & logistics", "New Year's Eve: ==75 lakh orders,== two apps, one night", "31 Dec 2025, company-reported. Your driver app gets the same test.", ["Offline mode", "Proof of delivery", "?Clear pay"])]),
 ("li-tue-rcm", "linkedin", [
   stat("GST, from 1 January 2027", "IRN", "for every ==RCM self-invoice==", "Notification 04/2026-CT. Firms already on e-invoicing."),
   lst("Where it breaks", "Bills that ==arrive on paper==", ["Transport and labour from unregistered suppliers", "Photos on WhatsApp, typed in later", "No IRN: input tax credit at risk"], 2),
   lst("The fix", "Read. Flag. ==Approve.==", ["Document AI reads every bill", "It flags the ones under reverse charge", "Your accountant approves, the system gets the IRN"], 2)]),
 ("li-wed-agent", "linkedin", [stat("Fintech & lending", "41%", "let AI agents ==approve big decisions==", "Only 6% can watch, stop and undo them. EY survey, Dec 2026.")]),
 ("li-thu-clinic", "linkedin", [hl("Clinics & doctors", "A clinic website is a net. ==Patients are in the water.==", "Ads, Google, social media: at least one has to run.", ["Timings", "Doctor", "?Book button"])]),
 ("li-fri-store", "linkedin", [stat("Online stores", "60%", "were ==never recommended== by AI", "9,720 stores, 58,320 AI shopping queries. Recomaze, 2026.")]),
 ("li-sat-proof", "linkedin", [lst("Behind 500+ app projects", "Our ==everyday== stack", ["React, Next.js, Node.js", "Python: Django, FastAPI", "Flutter, React Native, AWS"], 0)]),
 ("lp-mon-reply", "linkedin", [st("Holiday inbox", "One business day. ==Every enquiry.==", "Even in the week between Christmas and New Year.")]),
 ("lp-sat-trial", "linkedin", [st("Hiring in January", "Try the developer ==for 7 days.==", "Then decide. Not after five rounds.")]),
 ("ig-mon-rcm", "instagram", [st("Factories & traders", "1 January: RCM self-invoices ==need an IRN.==", "If your firm already does e-invoicing.")]),
 ("ig-sat-store", "instagram", [st("Online store owners", "Can AI read ==your product page?==", "Comment PRODUCT. Free 20-minute call.")]),
 ("ig-sun-clinic", "instagram", [st("Clinics & doctors", "Timings. Doctor. ==Book button.==", "Comment CLINIC. Free cost and timeline estimate.")]),
 ("fb-thu-rcm", "facebook", [hl("Manufacturers & traders", "From 1 January, RCM bills ==need an IRN==", "Bills from unregistered suppliers, if your firm already does e-invoicing.", ["Transport", "Labour", "?Self-invoice"])]),
 ("fb-sat-agent", "facebook", [st("Loan & payment businesses", "Your AI agent needs ==an off switch.==", "And a person who approves refunds and limits.")]),
 ("fb-sun-store", "facebook", [st("Online sellers", "Write product pages ==AI can read.==", "Comment PRODUCT. Free 20-minute call.")]),
 ("th-tue-driver", "instagram", [st("New Year's Eve", "What breaks first ==on your busiest night?==", "Signal, proof of delivery, or payouts?")]),
 ("th-thu-store", "instagram", [stat("Online stores", "60%", "never ==recommended by AI==", "9,720 stores tested. Recomaze, 2026.")]),
]

posts = []
for rid, (music, frames) in REELS.items():
    posts.append({"id": rid, "platform": "instagram", "format": "reel", "seconds_per_slide": 3.2, "music": music,
                  "slides": [f[0] for f in frames]})
    d = W / rid; d.mkdir(exist_ok=True)
    (d / "vo-en.txt").write_text("\n".join(f[1] for f in frames) + "\n")
    (d / "vo-hi.txt").write_text("\n".join(f[2] for f in frames) + "\n")
for pid, plat, slides in IMAGES:
    posts.append({"id": pid, "platform": plat, "format": "carousel" if len(slides) > 1 else "image", "slides": slides})
(W / "week.json").write_text(json.dumps({"handle": "@official_softnear", "posts": posts}, indent=1, ensure_ascii=False))
print(len(posts), "posts")
