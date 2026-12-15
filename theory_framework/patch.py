import os

with open("generate_book.py", "r", encoding="utf-8") as f:
    text = f.read()

# Replace TOC
old_toc = """toc = [
    ("प्रस्तावना", "Why this book?"),
    ("अध्याय 1: आधुनिक ब्रह्माण्ड विज्ञान की संकट", "The Crisis in Modern Cosmology"),
    ("अध्याय 2: ज्यामितीय व्यवधान — Torsion (मरोड़)", "What is Torsion?"),
    ("अध्याय 3: MMT — संशोधित माप सिद्धान्त", "Modified Measure Theory"),
    ("अध्याय 4: BEC — बोस-आइंस्टाइन संघनन", "Bose-Einstein Condensate"),
    ("अध्याय 5: RBIC का जन्म — Interval ΔL का उदय", "The Birth of RBIC"),
    ("अध्याय 6: रामानुजन और शून्य ऊर्जा की समस्या", "Ramanujan & Vacuum Catastrophe"),
    ("अध्याय 7: Grand Unified Action — महान एकीकृत क्रिया", "The Grand Unified Action"),
    ("अध्याय 8: हबल तनाव — एक रहस्य", "The Hubble Tension Mystery"),
    ("अध्याय 9: RBIC से हबल तनाव का समाधान", "Hubble Tension Resolution"),
    ("अध्याय 10: MCMC — डेटा से प्रमाण", "MCMC Observational Proof"),
    ("अध्याय 11: S₈ तनाव और RBIC", "S8 Tension"),
    ("अध्याय 12: भविष्यवाणियाँ और परीक्षण", "Predictions & Tests"),
    ("उपसंहार", "Conclusion"),
]"""

new_toc = """toc = [
    ("प्रस्तावना", "Why this book?"),
    ("अध्याय 1: दर्शन और उद्गम — अन्तराल (Interval) क्या है?", "The Train Analogy & Interval Philosophy"),
    ("अध्याय 2: बिग बैंग, समय का भंवर और Torsion", "Big Bang, Time Vortex & Torsion"),
    ("अध्याय 3: Gravity Decoupling और ब्रह्माण्डों का टूटना", "Collisions and Gravity Decoupling"),
    ("अध्याय 4: आधुनिक ब्रह्माण्ड विज्ञान की संकट", "The Crisis in Modern Cosmology"),
    ("अध्याय 5: ज्यामितीय व्यवधान — Torsion का गणित", "Mathematical Torsion"),
    ("अध्याय 6: MMT — संशोधित माप सिद्धान्त", "Modified Measure Theory"),
    ("अध्याय 7: BEC — बोस-आइंस्टाइन संघनन", "Bose-Einstein Condensate"),
    ("अध्याय 8: RBIC का जन्म — Interval ΔL का उदय", "The Birth of RBIC"),
    ("अध्याय 9: रामानुजन और शून्य ऊर्जा की समस्या", "Ramanujan & Vacuum Catastrophe"),
    ("अध्याय 10: Grand Unified Action — महान एकीकृत क्रिया", "The Grand Unified Action"),
    ("अध्याय 11: हबल तनाव — एक रहस्य", "The Hubble Tension Mystery"),
    ("अध्याय 12: RBIC से हबल तनाव का समाधान", "Hubble Tension Resolution"),
    ("अध्याय 13: MCMC — डेटा से प्रमाण", "MCMC Observational Proof"),
    ("अध्याय 14: S₈ तनाव और RBIC", "S8 Tension"),
    ("अध्याय 15: भविष्यवाणियाँ और परीक्षण", "Predictions & Tests"),
    ("उपसंहार", "Conclusion"),
]"""

text = text.replace(old_toc, new_toc)

# Insert new chapters before original Chapter 1
new_chapters = """# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 1: INTERVAL PHILOSOPHY
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 1: दर्शन और उद्गम — अन्तराल (Interval) क्या है?", level=1)
add_heading("1.1 ट्रेन के डिब्बों का उदाहरण", level=2)
add_para(
    "RBIC की नींव एक गहरी दार्शनिक सोच पर आधारित है। ब्रह्माण्ड कोई एक अकेली, "
    "असीमित चादर नहीं है, बल्कि यह एक कतार की तरह है जो एक 'अन्तराल' (Interval) "
    "लिए आगे (चारों तरफ) बढ़ रहा है।", indent=True
)
add_box(
    "मान लीजिये एक ट्रेन के डिब्बे जो एक दूसरे से एक अन्तराल (gap) लिए हुए जुड़े हैं। "
    "जब ट्रेन चलती है, तो पीछे का डब्बा अन्तराल बनाये हुए जुड़ाव के साथ चलता है। "
    "वह न तो आगे निकलेगा और न ही आगे के डिब्बे से टकराएगा। परन्तु डिब्बे में बैठा "
    "व्यक्ति इस अन्तराल को पार करके आगे जा सकता है।",
    title="ट्रेन की उपमा"
)
add_heading("1.2 ब्रह्माण्ड और स्पेस का जुड़ाव", level=2)
add_para(
    "इसी तरह, ब्रह्माण्ड एक स्पेस से दूसरे स्पेस के एक अन्तराल से जुड़ा रहता है। "
    "एक स्पेस दूसरे स्पेस में विलय (merge) नहीं होता। केवल एक कॉसमॉस, जिसमें तारे, "
    "गैलेक्सी और interstellar तत्व हैं, वो अन्तराल पार कर आगे की तरफ जाते हैं।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 2: BIG BANG & TIME VORTEX
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 2: बिग बैंग, समय का भंवर और Torsion", level=1)
add_heading("2.1 खाली स्पेस और सूक्ष्मकण", level=2)
add_para(
    "अगर हम स्पेस को 'खाली' कर दें, तो वह वास्तव में खाली नहीं होता। अँधेरे स्पेस में "
    "अदृश्य, सूक्ष्म और प्राथमिक कण होते हैं। ये हमेशा अस्थिर अवस्था (unstable state) "
    "में रहते हैं।", indent=True
)
add_para(
    "जब इन कणों (या नाभिकों) में एक 'इकाई समय' (Unit of time) जुड़ जाती है, तो "
    "नए तत्वों का निर्माण होता है। इसे ही हम बिग बैंग कहते हैं। "
    "यानी बिग बैंग ब्रह्माण्ड के नए जीवन की उत्पत्ति है, जो पहले से मौजूद खाली "
    "स्पेस (अदृश्य कणों के साथ) में तत्वों के फैलाव से होती है।", indent=True
)
add_heading("2.2 समय का भंवर (Time Vortex)", level=2)
add_para(
    "यह अन्तराल जो ब्रह्माण्ड को ब्रह्माण्ड से मिलाता है, अत्यधिक क्षमता लिए होता है। "
    "इसमें प्रकाश को भी मोड़ देने की ताकत होती है। इसके दो मुहाने होंगे — एक तरफ ब्लैक "
    "होल जैसी व्यवस्था और दूसरी तरफ वाइट होल (White hole) जैसी अव्यवस्थित व्यवस्था जो रास्ता खोलेगी।", indent=True
)
add_para(
    "इसे Schwarzschild थ्रोट कहते हैं, जो एक अन्तराल होगा जहाँ 'समय का भंवर' (Time Vortex) "
    "बनेगा। जैसे ब्लैक होल के क्षैतिज घटना पर समय ठहर जाता है, वैसे ही अन्तराल पर भी होगा। "
    "यहाँ हम केवल एक सेकंड के 100वें भाग में ही पीछे जा सकते हैं — समय का भूतकाल ऊर्जा "
    "में परिवर्तित हो जायेगा।", indent=True
)
add_heading("2.3 Torsion (मरोड़) का दर्शन", level=2)
add_para(
    "भौतिकी में 'Torsion' (मरोड़) इसी समय के भंवर और अन्तराल के घुमाव का गणितीय रूप है। "
    "जब एक ब्रह्माण्ड दूसरे से अन्तराल के माध्यम से जुड़ता है, और दोनों के समय (Time flow) "
    "में अंतर होता है, तो वह अन्तराल अंतरिक्ष-काल में एक मरोड़ (Twist) पैदा करता है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 3: GRAVITY DECOUPLING
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 3: Gravity Decoupling और ब्रह्माण्डों का टूटना", level=1)
add_heading("3.1 समय का हेर-फेर", level=2)
add_para(
    "जब ब्रह्माण्ड में तत्वों का द्रव्यमान बढ़ता है, तो उसका आकार बदलता है। क्योंकि एक स्पेस "
    "दूसरे स्पेस से जुड़ा है, तो आकार में बदलाव से अन्तराल बढ़ेगा या घटेगा। यह अन्तराल "
    "दोनों स्पेस के लिए 'समय की हेर-फेर' कर देता है।", indent=True
)
add_heading("3.2 Gravity Decoupling का सिद्धांत", level=2)
add_para(
    "जब अन्तराल बहुत बढ़ जाता है, या ब्रह्माण्ड संकुचन (contraction) करने लगता है, "
    "तो समय का बहाव टूट जाता है। प्रथम ब्रह्माण्ड दूसरे ब्रह्माण्ड से अलग हो जाता है। "
    "इस प्रक्रिया को Gravity Decoupling (गुरुत्वाकर्षण का अलगाव) कहते हैं। "
    "यहाँ एक ब्रह्माण्ड दूसरे के गुरुत्वाकर्षण से मुक्त होकर स्वतंत्र रूप से "
    "विकसित होने लगता है।", indent=True
)
add_heading("3.3 टकराना और महाविस्फोट (t=0)", level=2)
add_para(
    "यदि दो अलग-अलग दिशा से आते मुक्त ब्रह्माण्ड आपस में टकराएं, तो महाविस्फोट होगा "
    "जहाँ समय t=0 हो जायेगा। t=0 पर अनंत ऊर्जा का निर्माण होगा जो एक कृष्ण जगह "
    "(Black void) का निर्माण करेगी, और एक नए ब्रह्माण्ड की शुरुआत होगी।", indent=True
)
page_break()

"""

text = text.replace('add_heading("अध्याय 1: आधुनिक ब्रह्माण्ड विज्ञान की संकट", level=1)', new_chapters + 'add_heading("अध्याय 4: आधुनिक ब्रह्माण्ड विज्ञान की संकट", level=1)')

# Now we need to increment all original chapters 1 to 12 -> 4 to 15
text = text.replace('add_heading("अध्याय 2: ज्यामितीय व्यवधान — Torsion (मरोड़)", level=1)', 'add_heading("अध्याय 5: ज्यामितीय व्यवधान — Torsion का गणित", level=1)')
text = text.replace('add_heading("अध्याय 3: MMT — संशोधित माप सिद्धान्त", level=1)', 'add_heading("अध्याय 6: MMT — संशोधित माप सिद्धान्त", level=1)')
text = text.replace('add_heading("अध्याय 4: BEC — बोस-आइंस्टाइन संघनन", level=1)', 'add_heading("अध्याय 7: BEC — बोस-आइंस्टाइन संघनन", level=1)')
text = text.replace('add_heading("अध्याय 5: RBIC का जन्म — Interval ΔL का उदय", level=1)', 'add_heading("अध्याय 8: RBIC का जन्म — Interval ΔL का उदय", level=1)')
text = text.replace('add_heading("अध्याय 6: रामानुजन और शून्य ऊर्जा की समस्या", level=1)', 'add_heading("अध्याय 9: रामानुजन और शून्य ऊर्जा की समस्या", level=1)')
text = text.replace('add_heading("अध्याय 7: Grand Unified Action — महान एकीकृत क्रिया", level=1)', 'add_heading("अध्याय 10: Grand Unified Action — महान एकीकृत क्रिया", level=1)')
text = text.replace('add_heading("अध्याय 8: हबल तनाव — एक रहस्य", level=1)', 'add_heading("अध्याय 11: हबल तनाव — एक रहस्य", level=1)')
text = text.replace('add_heading("अध्याय 9: RBIC से हबल तनाव का समाधान", level=1)', 'add_heading("अध्याय 12: RBIC से हबल तनाव का समाधान", level=1)')
text = text.replace('add_heading("अध्याय 10: MCMC — डेटा से प्रमाण", level=1)', 'add_heading("अध्याय 13: MCMC — डेटा से प्रमाण", level=1)')
text = text.replace('add_heading("अध्याय 11: S₈ तनाव और RBIC", level=1)', 'add_heading("अध्याय 14: S₈ तनाव और RBIC", level=1)')
text = text.replace('add_heading("अध्याय 12: भविष्यवाणियाँ और परीक्षण", level=1)', 'add_heading("अध्याय 15: भविष्यवाणियाँ और परीक्षण", level=1)')

text = text.replace('RBIC_Theory_Book_Hindi.docx', 'RBIC_Theory_Book_Master.docx')

with open("generate_book_master.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Patch script complete.")
