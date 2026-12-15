import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(3.0)
    section.right_margin  = Cm(2.5)

# ── Helper functions ──────────────────────────────────────────────────────────
def add_title(text, size=28, color=(0,51,102), bold=True, center=True, space_before=0, space_after=12):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER if center else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after  = Pt(space_after)
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(*color)
    run.font.name = 'Cambria'
    return p

def add_heading(text, level=1):
    p = doc.add_paragraph()
    if level == 1:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after  = Pt(8)
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(18)
        run.font.color.rgb = RGBColor(0,51,102)
        run.font.name = 'Cambria'
    elif level == 2:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after  = Pt(6)
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(14)
        run.font.color.rgb = RGBColor(0,90,156)
        run.font.name = 'Calibri'
    elif level == 3:
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after  = Pt(4)
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(70,130,180)
        run.font.name = 'Calibri'
    return p

def add_para(text, indent=False, italic=False, size=11.5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.space_before = Pt(2)
    if indent:
        p.paragraph_format.first_line_indent = Cm(0.75)
    run = p.add_run(text)
    run.font.size  = Pt(size)
    run.font.name  = 'Calibri'
    run.italic     = italic
    return p

def add_equation(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after  = Pt(6)
    run = p.add_run(text)
    run.font.name  = 'Courier New'
    run.font.size  = Pt(11)
    run.font.color.rgb = RGBColor(80,0,80)
    return p

def add_box(text, title=""):
    if title:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run("▶ " + title)
        run.bold = True
        run.font.size  = Pt(11)
        run.font.color.rgb = RGBColor(0,80,0)
        run.font.name = 'Calibri'
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent  = Cm(0.8)
    p.paragraph_format.right_indent = Cm(0.8)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(8)
    run = p.add_run(text)
    run.font.size = Pt(11)
    run.font.name = 'Calibri'
    run.font.color.rgb = RGBColor(40,40,80)
    return p

def add_bullet(text, level=0):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent  = Cm(1.0 + level*0.6)
    p.paragraph_format.space_after  = Pt(3)
    run = p.add_run(text)
    run.font.size = Pt(11)
    run.font.name = 'Calibri'
    return p

def page_break():
    doc.add_page_break()

def add_separator():
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("─" * 60)
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(180,180,180)

# ══════════════════════════════════════════════════════════════════════════════
#  TITLE PAGE
# ══════════════════════════════════════════════════════════════════════════════
add_title("रामानुजन-बोस इंटरवल कॉस्मोलॉजी", size=30, space_before=60, space_after=6)
add_title("(RBIC)", size=22, color=(0,90,156), space_before=0, space_after=20)
add_title("एक सम्पूर्ण सैद्धान्तिक मार्गदर्शिका", size=18, color=(80,80,80), bold=False, space_before=0, space_after=40)

add_separator()
add_title("लेखक: शक्ति राव मानी", size=14, color=(60,60,60), bold=False, space_before=20, space_after=8)
add_title("इंदिरा गांधी राष्ट्रीय मुक्त विश्वविद्यालय, नई दिल्ली", size=12, color=(100,100,100), bold=False, space_before=0, space_after=40)
add_separator()
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CONTENTS PAGE
# ══════════════════════════════════════════════════════════════════════════════
add_title("विषय-सूची", size=20, space_before=10, space_after=16)

toc = [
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
]

for item, subtitle in toc:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(f"  {item}")
    run.bold = True
    run.font.size = Pt(11.5)
    run.font.name = 'Calibri'
    run.font.color.rgb = RGBColor(0,51,102)
    run2 = p.add_run(f"  —  {subtitle}")
    run2.font.size = Pt(10)
    run2.font.name = 'Calibri'
    run2.font.color.rgb = RGBColor(120,120,120)
    run2.italic = True

page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  PRASTAVNA
# ══════════════════════════════════════════════════════════════════════════════
add_title("प्रस्तावना", size=20, space_before=10)
add_para(
    "यह पुस्तक उन लोगों के लिए लिखी गई है जो भौतिकी में गहरी रुचि रखते हैं, "
    "लेकिन जिन्हें कोई औपचारिक विश्वविद्यालयी पृष्ठभूमि नहीं है। अगर आप सोचते हैं "
    "कि ब्रह्माण्ड कैसे काम करता है, क्यों आकाशगंगाएं उस रफ्तार से फैल रहीं हैं "
    "जो वैज्ञानिकों को उलझन में डाल रही है — तो यह पुस्तक आपके लिए है।", indent=True
)
add_para(
    "इस पुस्तक में हम एक नए सैद्धान्तिक ढाँचे — Ramanujan-Bose Interval Cosmology "
    "(RBIC) — को समझेंगे। हम पहले ब्रह्माण्ड के बुनियादी दर्शन (दर्शनशास्त्र) को समझेंगे, "
    "जैसे ब्रह्माण्ड का एक कतार (ट्रेन) के रूप में होना, और फिर उसे असली गणित से जोड़ेंगे।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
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

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 4: ORIGINAL CH 1
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 4: आधुनिक ब्रह्माण्ड विज्ञान की संकट", level=1)
add_heading("4.1 ΛCDM — मानक मॉडल क्या है?", level=2)
add_para(
    "जब भी हम ब्रह्माण्ड को समझने की बात करते हैं, तो वैज्ञानिक एक मॉडल का सहारा लेते हैं "
    "जिसे ΛCDM कहा जाता है। यहाँ Λ (Lambda) का अर्थ है Dark Energy (अंधेरी ऊर्जा) — "
    "वह रहस्यमयी शक्ति जो ब्रह्माण्ड के विस्तार को तेज कर रही है। CDM का अर्थ है "
    "Cold Dark Matter — वह अदृश्य पदार्थ जिसे हम देख नहीं सकते लेकिन जिसका गुरुत्वाकर्षण "
    "प्रभाव हम महसूस करते हैं।", indent=True
)
add_para(
    "यह मॉडल बहुत सफल रहा है। लेकिन जैसे-जैसे हमारे दूरबीन और उपकरण "
    "अधिक सटीक होते गए, इस मॉडल में दरारें दिखने लगीं।", indent=True
)

add_heading("4.2 तीन बड़ी समस्याएं", level=2)
add_heading("समस्या 1: Cosmological Constant Problem", level=3)
add_para(
    "क्वांटम भौतिकी कहती है कि खाली स्थान (Vacuum) में भी ऊर्जा होती है "
    "— इसे Zero-Point Energy कहते हैं। जब हम इस ऊर्जा की गणना करते हैं, "
    "तो यह हमारे ब्रह्माण्ड में जो Dark Energy देखी गई है, उससे 10¹²⁰ गुना अधिक निकलती है।", indent=True
)

add_heading("समस्या 2: Hubble Tension (हबल तनाव)", level=3)
add_para(
    "हबल स्थिरांक (H₀) वह संख्या है जो बताती है कि ब्रह्माण्ड कितनी तेजी से फैल रहा है। "
    "इसे दो अलग-अलग तरीकों से मापा गया:", indent=True
)
add_bullet("प्रारंभिक ब्रह्माण्ड से (CMB): H₀ ≈ 67.4 km/s/Mpc")
add_bullet("आज के स्थानीय ब्रह्माण्ड से: H₀ ≈ 73.0 km/s/Mpc")
add_para(
    "दोनों मापों में 5.1σ का अंतर है — जिसका मतलब है कि यह अंतर वास्तविक है।", indent=True
)

add_heading("समस्या 3: S₈ Tension", level=3)
add_para(
    "S₈ एक संख्या है जो बताती है कि ब्रह्माण्ड में पदार्थ कितना गुच्छा (Clumped) "
    "बना रहा है। CMB के अनुसार पदार्थ अधिक गुच्छा होना चाहिए था, लेकिन प्रयोग बताते हैं "
    "कि यह कम है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 5: ORIGINAL CH 2
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 5: ज्यामितीय व्यवधान — Torsion का गणित", level=1)
add_heading("5.1 सामान्य सापेक्षता और ज्यामिति", level=2)
add_para(
    "आइंस्टाइन की सामान्य सापेक्षता (GR) कहती है कि गुरुत्वाकर्षण "
    "कोई बल नहीं है, बल्कि यह अंतरिक्ष-काल की वक्रता (Curvature) है।", indent=True
)
add_heading("5.2 Torsion क्या है?", level=2)
add_para(
    "सामान्य GR में वक्रता को Riemann Tensor से दर्शाते हैं जहाँ Torsion = 0 माना जाता है। "
    "लेकिन क्या होगा यदि Torsion = 0 की यह धारणा हटा दी जाए? तब अंतरिक्ष-काल में एक "
    "अतिरिक्त 'मरोड़' आ जाती है। इसे ही Torsion कहते हैं।", indent=True
)
add_para("RBIC में Torsion tensor इस प्रकार उत्पन्न होती है:")
add_equation("∇^(Γ)_λ [Φ(Ψ_I) · g^(μν)] = 0")
add_para(
    "जब Φ ≠ √-g होता है, तो Torsion non-zero हो जाती है। यह Torsion ही "
    "dynamical dark energy का स्रोत बन जाती है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 6: ORIGINAL CH 3
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 6: MMT — संशोधित माप सिद्धान्त", level=1)
add_heading("6.1 Standard Action", level=2)
add_equation("S_GR = ∫ √(-g) · [R / (2κ²) + L_m] · d⁴x")

add_heading("6.2 MMT में क्या बदलाव आया?", level=2)
add_para(
    "Dr. Guendelman और Dr. Sur ने एक क्रांतिकारी विचार दिया: √(-g) को एक dynamic field Φ से बदल दो।", indent=True
)
add_equation("S_MMT = ∫ Φ(φ) · [R / (2κ²) + L_m] · d⁴x + ∫ √(-g) · L_BEC · d⁴x")

add_heading("6.3 MMT की समस्या", level=2)
add_para(
    "MMT mathematically बहुत elegant है, लेकिन यह measure field Φ physically क्या है? "
    "RBIC Paper 1 इसी सवाल का जवाब देता है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 7: ORIGINAL CH 4
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 7: BEC — बोस-आइंस्टाइन संघनन", level=1)
add_heading("7.1 BEC क्या है?", level=2)
add_para(
    "जब Bosonic कणों को बहुत कम तापमान पर लाया जाता है, तो सभी कण एक ही quantum state में "
    "गिर जाते हैं। इसे BEC कहते हैं।", indent=True
)

add_heading("7.2 RBIC का Key Insight: Φ ≡ Ψ_I", level=2)
add_para("RBIC कहता है:", indent=True)
add_box("MMT का measure field Φ = Cosmological BEC का macroscopic wavefunction Ψ_I")
add_para(
    "इस identification से MMT को एक concrete physical reality मिलती है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 8: ORIGINAL CH 5
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 8: RBIC का जन्म — Interval ΔL का उदय", level=1)
add_heading("8.1 Interval क्या है?", level=2)
add_para(
    "Interval (ΔL) एक fundamental geometric scale है जो ब्रह्माण्ड की ज्यामिति में built-in है। "
    "यह BEC के Compton Wavelength से emerge होता है:", indent=True
)
add_equation("ΔL ≡ λ_C = ℏ / (m_eff · c)")

add_heading("8.2 क्या ΔL Lorentz Invariance तोड़ता है?", level=2)
add_para(
    "RBIC का जवाब: ΔL एक static, rigid lattice नहीं है। यह BEC condensate की "
    "एक fluid property है। इसलिए यह LVK (Gravitational Wave) और Fermi-LAT "
    "constraints को आसानी से satisfy करता है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 9: ORIGINAL CH 6
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 9: रामानुजन और शून्य ऊर्जा की समस्या", level=1)
add_heading("9.1 रामानुजन का Partition Formula", level=2)
add_para(
    "Srinivasa Ramanujan ने Partition Function p(n) का एक asymptotic formula derive किया:", indent=True
)
add_equation("p(n) ≈ (1/(4n√3)) · exp(π√(2n/3))")

add_heading("9.2 Cosmological Horizon", level=2)
add_para(
    "Paper 2 का core idea यह है: ब्रह्माण्ड का Apparent Horizon एक Inverted Black Hole के समान है। "
    "जब हम Ramanujan formula को vacuum energy integral में use करते हैं, तो Steepest Descent Method से "
    "Vacuum Energy diverge नहीं होती, बल्कि exponentially suppress होती है।", indent=True
)
add_equation("B_RB(z) ∝ (1/M_*²) · exp(-π²ℏH(z)/M_*)")
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 10: ORIGINAL CH 7
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 10: Grand Unified Action — महान एकीकृत क्रिया", level=1)
add_heading("10.1 Grand Unified RBIC Action", level=2)
add_equation(
    "S_RBIC = ∫ d⁴x { Φ(Ψ_I) [R(g,Γ)/(2κ²) + L_m]\n"
    "                + √(-g) [L_BEC(Ψ_I) - B_RB(z) · M_Pl²/κ² · R · Ψ_I²] }"
)
add_heading("10.2 Late-Time Numerical Verification", level=2)
add_para(
    "Best-fit mass ratio M_ratio ≈ 200 का उपयोग करने पर:", indent=True
)
add_equation("Ω_Λ^(RBIC) ≈ 0.684")
add_para("यह Planck 2018 के result से exact match करता है!", indent=True)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 11: ORIGINAL CH 8
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 11: हबल तनाव — एक रहस्य", level=1)
add_heading("11.1 Tension कितनी बड़ी है?", level=2)
add_equation("ΔH₀² = H₀²(local) - H₀²(CMB) = 797.4 km²/s²/Mpc²")
add_para(
    "यह 5.1σ (sigma) discrepancy है। RBIC का दावा है कि H₀ tension कोई error नहीं है, "
    "यह इस बात का proof है कि universe dynamically evolve हो रहा है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 12: ORIGINAL CH 9
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 12: RBIC से हबल तनाव का समाधान", level=1)
add_heading("12.1 Three Physical Mechanisms", level=2)
add_bullet("Mechanism 1: Jeans Scale Transition (62.4%) - λ_J evolution from 0.15 Mpc to > 100 Mpc.")
add_bullet("Mechanism 2: Large-Scale Structure (1.0%) - Kinematic velocity field variance.")
add_bullet("Mechanism 3: BRB Dark Energy Activation (1.7%) - Ramanujan-Bose Condensate late-time activation.")
add_para("RBIC 74.4% tension explain करता है।", indent=True)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 13: ORIGINAL CH 10
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 13: MCMC — डेटा से प्रमाण", level=1)
add_heading("13.1 MCMC Setup", level=2)
add_para("1679 real-world data points: Pantheon+SH0ES, DESI DR1/DR2 BAO, Planck 2018, f σ₈.", indent=True)
add_heading("13.2 Key Validation", level=2)
add_para(
    "MCMC ने α₀ < 0.0031 (95% CL) constrain किया। यह DMZ decomposition की prediction "
    "(α₀ < 0.020) से consistent है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 14: ORIGINAL CH 11
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 14: S₈ तनाव और RBIC", level=1)
add_para(
    "RBIC में BEC condensate activate होने के बाद effective gravitational coupling "
    "reduce हो जाता है।", indent=True
)
add_equation("S₈^(RBIC) = 0.791 ± 0.018")
add_para("यह Weak Lensing surveys के result के करीब है।", indent=True)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 15: ORIGINAL CH 12
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 15: भविष्यवाणियाँ और परीक्षण", level=1)
add_bullet("Prediction 1: Dynamic Dark Energy - w_eff(z=0.5) ≈ -0.97 ± 0.03")
add_bullet("Prediction 2: Anisotropic Hubble Flow - δH₀ ≈ 1.7 km/s/Mpc")
add_bullet("Prediction 3: Condensate Oscillation Signature")
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  UPSANHAR
# ══════════════════════════════════════════════════════════════════════════════
add_heading("उपसंहार — एक पूरी यात्रा", level=1)
add_para(
    "रामानुजन की Number Theory, Sur Sir की Modified Measure Theory, और दार्शनिक "
    "ट्रेन एनालॉजी (Interval Philosophy) ने मिलकर RBIC को जन्म दिया। "
    "यह साबित करता है कि ब्रह्माण्ड एक जीवित इकाई है जो अन्तरालों के माध्यम से "
    "अन्य ब्रह्माण्डों से जुड़ा है। Torsion और Gravity Decoupling कोई त्रुटियाँ नहीं, "
    "बल्कि इस ब्रह्माण्डीय नृत्य के स्वाभाविक नियम हैं।", indent=True
)
add_separator()
add_title("— समाप्त —", size=16, color=(120,120,120), bold=False, space_before=20)

output_path = r"D:\research\RBIC_Book\RBIC_Theory_Book_Full.docx"
doc.save(output_path)
print(f"Book fully rebuilt successfully: {output_path}")
