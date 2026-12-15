from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
import docx
import os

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
#  TOC
# ══════════════════════════════════════════════════════════════════════════════
add_title("विषय-सूची", size=20, space_before=10, space_after=16)

toc = [
    ("प्रस्तावना", "Why this book?"),
    ("अध्याय 1: आधुनिक ब्रह्माण्ड विज्ञान की संकट", "The Crisis in Modern Cosmology"),
    ("अध्याय 2: ज्यामितीय व्यवधान — Torsion", "What is Torsion & Time Vortex?"),
    ("अध्याय 3: MMT — संशोधित माप सिद्धान्त", "Modified Measure Theory"),
    ("अध्याय 4: BEC — बोस-आइंस्टाइन संघनन", "Bose-Einstein Condensate"),
    ("अध्याय 5: RBIC का जन्म — Interval ΔL का दर्शन", "The Train Analogy & Interval"),
    ("अध्याय 6: ब्रह्माण्डों का टूटना — Gravity Decoupling", "Gravity Decoupling & Collisions"),
    ("अध्याय 7: रामानुजन और शून्य ऊर्जा की समस्या", "Ramanujan & Vacuum Catastrophe"),
    ("अध्याय 8: Grand Unified Action", "The Grand Unified Action"),
    ("अध्याय 9: हबल तनाव — एक रहस्य", "The Hubble Tension Mystery"),
    ("अध्याय 10: RBIC से हबल तनाव का समाधान", "Hubble Tension Resolution"),
    ("अध्याय 11: MCMC — डेटा से प्रमाण", "MCMC Observational Proof"),
    ("अध्याय 12: S₈ तनाव और RBIC", "S8 Tension"),
    ("अध्याय 13: भविष्यवाणियाँ और परीक्षण", "Predictions & Tests"),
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
#  CHAPTER 1
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 1: आधुनिक ब्रह्माण्ड विज्ञान की संकट", level=1)
add_para("जब भी हम ब्रह्माण्ड को समझने की बात करते हैं, तो वैज्ञानिक ΛCDM मॉडल का सहारा लेते हैं। "
         "यह मॉडल बहुत सफल रहा है, लेकिन इसमें तीन बड़ी समस्याएं हैं:", indent=True)
add_bullet("Cosmological Constant Problem (ब्रह्माण्डीय स्थिरांक की समस्या)")
add_bullet("Hubble Tension (हबल तनाव)")
add_bullet("S₈ Tension (संरचना वृद्धि का तनाव)")
add_para("ये समस्याएं यह संकेत देती हैं कि भौतिकी में कुछ नया जोड़ने की जरूरत है।", indent=True)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 2: TORSION (Updated with Time Vortex)
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 2: ज्यामितीय व्यवधान — Torsion (मरोड़)", level=1)
add_heading("2.1 Torsion क्या है?", level=2)
add_para(
    "सामान्य सापेक्षता में अंतरिक्ष-काल की ज्यामिति को बिना किसी 'मरोड़' (twist) के "
    "माना जाता है (Torsion = 0)। लेकिन क्या होगा यदि यह शून्य न हो? अंतरिक्ष-काल में एक "
    "अतिरिक्त 'मरोड़' आ जाती है जिसे Torsion कहते हैं।", indent=True
)

add_heading("2.2 समय का भंवर और Torsion का असली रूप", level=2)
add_para(
    "RBIC में, Torsion कोई गणितीय कल्पना मात्र नहीं है, बल्कि इसका एक गहरा भौतिक अर्थ है। "
    "जब एक ब्रह्माण्ड दूसरे से 'अन्तराल' (Interval) के माध्यम से जुड़ता है, तो वह अन्तराल "
    "एक Schwarzschild थ्रोट (ब्लैक होल/वाइट होल जैसी संरचना) का काम करता है।", indent=True
)
add_para(
    "इस थ्रोट के पास समय का प्रवाह ठहर जाता है और एक 'समय का भंवर' (Time Vortex) बन जाता है। "
    "ठीक जैसे ब्लैक होल के क्षैतिज घटना (Event Horizon) पर समय ठहर जाता है। इस अन्तराल में "
    "प्रकाश को भी मोड़ने की ताकत होती है। जब दोनों ब्रह्माण्डों के समय (Time flow) में "
    "अंतर होता है, तो वह अन्तराल अंतरिक्ष-काल में मरोड़ पैदा करता है।", indent=True
)
add_box(
    "अर्थात्: Torsion वास्तव में दो ब्रह्माण्डों के बीच समय और ऊर्जा के प्रवाह के कारण "
    "उत्पन्न होने वाला एक भौतिक भंवर (Physical Vortex) है। यहाँ समय का भूतकाल ऊर्जा में "
    "परिवर्तित हो जाता है।",
    title="Torsion का दर्शन"
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 3: MMT
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 3: MMT — संशोधित माप सिद्धान्त", level=1)
add_para("MMT (Modified Measure Theory) में standard volume element √(-g) को "
         "एक dynamic field Φ से बदला जाता है। यह mismatch ही Torsion को जन्म देता है।", indent=True)
add_equation("S_MMT = ∫ Φ(φ) · [R / (2κ²) + L_m] · d⁴x")
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 4: BEC
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 4: BEC — बोस-आइंस्टाइन संघनन", level=1)
add_para("RBIC का मुख्य विचार है कि MMT का Φ field वास्तव में एक Cosmological "
         "Bose-Einstein Condensate का wavefunction Ψ_I है (Φ ≡ Ψ_I)।", indent=True)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 5: THE INTERVAL (Deep Philosophy)
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 5: RBIC का जन्म — Interval ΔL का दर्शन", level=1)
add_heading("5.1 ट्रेन के डिब्बों का उदाहरण", level=2)
add_para(
    "RBIC की मूल संरचना को समझने के लिए, ब्रह्माण्ड को एक असीमित चादर की जगह "
    "एक कतार के रूप में देखें, जो एक 'अन्तराल' (Interval) लिए आगे बढ़ रहा है।", indent=True
)
add_box(
    "मान लीजिये एक ट्रेन के डिब्बे जो एक दूसरे से एक अन्तराल (gap) लिए हुए जुड़े हैं। "
    "जब ट्रेन चलती है, तो पीछे का डब्बा अन्तराल बनाये हुए जुड़ाव के साथ चलता है। "
    "वह न तो आगे निकलेगा और न ही आगे के डिब्बे से टकराएगा। परन्तु डिब्बे में बैठा "
    "व्यक्ति इस अन्तराल को पार करके आगे जा सकता है।",
    title="ट्रेन की उपमा"
)
add_para(
    "इसी तरह, ब्रह्माण्ड एक स्पेस से दूसरे स्पेस के एक अन्तराल से जुड़ा रहता है। "
    "एक स्पेस दूसरे स्पेस में विलय (merge) नहीं होता। केवल एक कॉसमॉस, जिसमें तारे, "
    "गैलेक्सी और interstellar तत्व हैं, वो अन्तराल पार कर आगे की तरफ जाते हैं।", indent=True
)

add_heading("5.2 खाली स्पेस, सूक्ष्मकण और बिग बैंग", level=2)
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
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 6: GRAVITY DECOUPLING (New Chapter)
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 6: ब्रह्माण्डों का टूटना — Gravity Decoupling", level=1)
add_heading("6.1 समय का हेर-फेर और Gravity Decoupling", level=2)
add_para(
    "जब ब्रह्माण्ड में तत्वों का द्रव्यमान बढ़ता है, तो उसका आकार बदलता है। क्योंकि एक स्पेस "
    "दूसरे स्पेस से जुड़ा है, तो आकार में बदलाव से अन्तराल बढ़ेगा या घटेगा। यह अन्तराल "
    "दोनों स्पेस के लिए 'समय की हेर-फेर' (Time manipulation) कर देता है।", indent=True
)
add_para(
    "जब अन्तराल बहुत बढ़ जाता है, या ब्रह्माण्ड संकुचन (contraction) करने लगता है, "
    "तो समय का बहाव टूट जाता है। प्रथम ब्रह्माण्ड दूसरे ब्रह्माण्ड से अलग हो जाता है। "
    "इस प्रक्रिया को Gravity Decoupling (गुरुत्वाकर्षण का अलगाव) कहते हैं। "
    "यहाँ एक ब्रह्माण्ड दूसरे के गुरुत्वाकर्षण से मुक्त होकर स्वतंत्र रूप से "
    "विकसित होने लगता है।", indent=True
)

add_heading("6.2 टकराना और महाविस्फोट (t=0)", level=2)
add_para(
    "यदि दो अलग-अलग दिशा से आते मुक्त ब्रह्माण्ड आपस में टकराएं, तो महाविस्फोट होगा "
    "जहाँ समय t=0 हो जायेगा। t=0 पर अनंत ऊर्जा का निर्माण होगा जो एक कृष्ण जगह "
    "(Black void) का निर्माण करेगी, और एक नए ब्रह्माण्ड की शुरुआत होगी।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 7: RAMANUJAN
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 7: रामानुजन और शून्य ऊर्जा की समस्या", level=1)
add_para(
    "अब इस दार्शनिक समझ को हम क्वांटम भौतिकी से जोड़ते हैं। Cosmological Horizon "
    "एक ब्लैक होल की तरह बर्ताव करता है, और रामानुजन के partition formula से हम "
    "Vacuum energy को regularize कर सकते हैं...", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 8: UNIFIED ACTION
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 8: Grand Unified Action", level=1)
add_para("यहाँ MMT, BEC, और Ramanujan Regularization एक साथ मिलते हैं...", indent=True)
add_equation("S_RBIC = ∫ d⁴x { Φ(Ψ_I) [R(g,Γ)/(2κ²) + L_m] + ... }")
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 9-13 (HUBBLE & MCMC)
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 9: हबल तनाव — एक रहस्य", level=1)
add_para("CMB vs Local Distance ladder (5.1σ tension).", indent=True)
page_break()

add_heading("अध्याय 10: RBIC से हबल तनाव का समाधान", level=1)
add_para("Jeans Scale transition, LSS, BRB Dark energy activation (74.4% resolution).", indent=True)
page_break()

add_heading("अध्याय 11: MCMC — डेटा से प्रमाण", level=1)
add_para("Pantheon+SH0ES, DESI BAO, Planck 2018. α₀ < 0.0031 constraint.", indent=True)
page_break()

add_heading("अध्याय 12: S₈ तनाव और RBIC", level=1)
add_para("S8 tension resolution via dynamic gravitational coupling.", indent=True)
page_break()

add_heading("अध्याय 13: भविष्यवाणियाँ और परीक्षण", level=1)
add_para("Dynamic Dark Energy, Anisotropic flow, Condensate oscillation.", indent=True)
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

output_path = r"D:\research\RBIC_Book\RBIC_Theory_Book_Hindi.docx"
doc.save(output_path)
print(f"Original Book updated successfully: {output_path}")
