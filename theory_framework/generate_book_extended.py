from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
import docx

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

def page_break():
    doc.add_page_break()

def add_separator():
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("─" * 60)
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(180,180,180)

# ══════════════════════════════════════════════════════════════════════════════
#  TITLE PAGE & TOC
# ══════════════════════════════════════════════════════════════════════════════

add_title("रामानुजन-बोस इंटरवल कॉस्मोलॉजी", size=30, space_before=60, space_after=6)
add_title("(RBIC)", size=22, color=(0,90,156), space_before=0, space_after=20)
add_title("एक सम्पूर्ण सैद्धान्तिक मार्गदर्शिका", size=18, color=(80,80,80), bold=False, space_before=0, space_after=40)

add_separator()
add_title("लेखक: शक्ति राव मानी", size=14, color=(60,60,60), bold=False, space_before=20, space_after=8)
add_title("इंदिरा गांधी राष्ट्रीय मुक्त विश्वविद्यालय, नई दिल्ली", size=12, color=(100,100,100), bold=False, space_before=0, space_after=40)
add_separator()

page_break()
add_title("विषय-सूची", size=20, space_before=10, space_after=16)

toc = [
    ("प्रस्तावना", "Why this book?"),
    ("अध्याय 1: दर्शन और उद्गम — अन्तराल क्या है?", "The Train Analogy & Interval Philosophy"),
    ("अध्याय 2: बिग बैंग, समय का भंवर और Torsion", "Big Bang, Time Vortex & Torsion"),
    ("अध्याय 3: Gravity Decoupling और ब्रह्माण्डों का टूटना", "Collisions and Gravity Decoupling"),
    ("अध्याय 4: आधुनिक ब्रह्माण्ड विज्ञान की संकट", "The Crisis in Modern Cosmology"),
    ("अध्याय 5: MMT — संशोधित माप सिद्धान्त", "Modified Measure Theory"),
    ("अध्याय 6: BEC — बोस-आइंस्टाइन संघनन", "Bose-Einstein Condensate"),
    ("अध्याय 7: रामानुजन और शून्य ऊर्जा की समस्या", "Ramanujan & Vacuum Catastrophe"),
    ("अध्याय 8: Grand Unified Action — महान एकीकृत क्रिया", "The Grand Unified Action"),
    ("अध्याय 9: हबल तनाव — एक रहस्य", "The Hubble Tension Mystery"),
    ("अध्याय 10: RBIC से हबल तनाव का समाधान", "Hubble Tension Resolution"),
    ("अध्याय 11: MCMC — डेटा से प्रमाण", "MCMC Observational Proof"),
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
#  NEW CHAPTER 1: INTERVAL PHILOSOPHY
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 1: दर्शन और उद्गम — अन्तराल (Interval) क्या है?", level=1)
add_heading("(The Train Analogy & Interval Philosophy — Paper 1 Foundation)", level=3)

add_para(
    "RBIC (Ramanujan-Bose Interval Cosmology) की नींव एक गहरी दार्शनिक सोच पर आधारित है। "
    "इस सिद्धान्त को गणितीय रूप (Paper 1) देने से पहले, इसका मूल विचार ब्रह्माण्ड की "
    "संरचना और उसके विस्तार को समझने से आया। ब्रह्माण्ड कोई एक अकेली, असीमित चादर नहीं है, "
    "बल्कि यह एक कतार की तरह है जो एक 'अन्तराल' (Interval) लिए आगे (चारों तरफ) बढ़ रहा है।", indent=True
)

add_heading("1.1 ट्रेन के डिब्बों का उदाहरण", level=2)
add_para(
    "इस तथ्य को इस तरह समझा जा सकता है कि मान लीजिये एक ट्रेन के डिब्बे जो एक दूसरे "
    "से एक 'अन्तराल' (gap/interval) लिए हुए जुड़े हैं। जब ट्रेन चलती है, तो पीछे का "
    "डब्बा अन्तराल बनाये हुए जुड़ाव के साथ चलता है। पीछे वाला डिब्बा उसके पीछे ही "
    "जुड़ा रहेगा, न कि आगे निकलेगा और न ही वो आगे के डिब्बे से टकराएगा। क्योंकि "
    "वे एक अन्तराल के अनुसार जुड़े हैं।", indent=True
)
add_para(
    "परन्तु, डिब्बे में बैठा व्यक्ति पीछे के डिब्बे से आगे के डिब्बे में इस अन्तराल "
    "को पार करके जा सकता है।", indent=True
)

add_heading("1.2 ब्रह्माण्ड और स्पेस का जुड़ाव", level=2)
add_para(
    "इस उदाहरण से समझें कि ब्रह्माण्ड एक स्पेस से दूसरे स्पेस के एक अन्तराल (Interval Space) "
    "से जुड़ा रहता है। अर्थात् एक स्पेस दूसरे स्पेस में विलय (merge) नहीं होता, न आगे जाता है। "
    "केवल एक कॉसमॉस, जिसमें तारे, गैलेक्सी और सभी interstellar तत्व हैं, वो अन्तराल पार कर "
    "आगे की तरफ जाते हैं। इस ब्रह्माण्ड में मौजूद तत्व दूसरे ब्रह्माण्ड में जा सकते हैं "
    "परन्तु पहला ब्रह्माण्ड दूसरे में विलय नहीं हो सकता।", indent=True
)

page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  NEW CHAPTER 2: BIG BANG, TIME VORTEX & TORSION
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 2: बिग बैंग, समय का भंवर और Torsion", level=1)
add_heading("(Big Bang, Time Vortex & The Birth of Torsion)", level=3)

add_heading("2.1 खाली स्पेस और सूक्ष्मकण", level=2)
add_para(
    "अब सवाल यह है कि यदि स्पेस खाली हो जाये तब? आपने देखा होगा कि एक कमरे से सभी "
    "बड़े तत्वों को हटा दें तो लगेगा कि कमरा खाली है, परन्तु ऐसा नहीं है। वहाँ "
    "अभी भी सूक्ष्मकण होते हैं जो प्रकाश में दिख जाते हैं। खाली स्पेस के साथ भी ऐसा ही है।", indent=True
)
add_para(
    "अँधेरे स्पेस में ये तत्व चमकते नहीं हैं, वे बहुत सूक्ष्म और प्राथमिक कण होते हैं। "
    "ये अदृश्य कण हमेशा अस्थिर अवस्था (unstable state) में रहते हैं और अपनी स्वयं की ऊर्जा "
    "से नए तत्व का निर्माण कर देते हैं (यहाँ नाभिकीय संलयन की बात की जा रही है)।", indent=True
)
add_para(
    "इनके द्वारा बने अन्य नाभिकों में तब एक 'इकाई समय' (Unit of time) जुड़ जाती है। "
    "नाभिकों में समय की इकाई जुड़ने से नए तत्वों और निहारिकाओं (nebulae) का निर्माण "
    "होता है। इसे ही हम 'बिग बैंग थ्योरी' के नाम से जानते हैं।", indent=True
)

add_heading("2.2 समय का हेर-फेर और अन्तराल", level=2)
add_para(
    "जैसे-जैसे तत्वों का निर्माण होता है, इनका फैलाव दूसरे स्पेस के अन्तराल की ओर आकर्षित "
    "होता है। स्पेस पहले से था और खाली था, तत्वों का अस्तित्व में आना भौतिक नियमों "
    "को उजागर करने जैसा हुआ। बिग बैंग ब्रह्माण्ड के नए जीवन की उत्पत्ति बताता है।", indent=True
)
add_para(
    "जब तत्वों का द्रव्यमान बढ़ता है, तो ब्रह्माण्ड का आकार बदलता है। क्योंकि एक स्पेस "
    "दूसरे स्पेस से जुड़ा है, तो जब प्रथम स्पेस के आकार में बदलाव होगा, तो अन्तराल बढ़ेगा "
    "या घटेगा। यही अन्तराल दोनों स्पेस के लिए 'समय की हेर-फेर' (Time manipulation) कर देगा। "
    "सीधे शब्दों में: दोनों ब्रह्माण्डों के लिए समय बराबर नहीं होगा।", indent=True
)

add_heading("2.3 अन्तराल, वाइट होल और समय का भंवर (Time Vortex)", level=2)
add_para(
    "यह अन्तराल जो ब्रह्माण्ड को ब्रह्माण्ड से मिलाता है, अत्यधिक क्षमता लिए होता है। "
    "इसमें प्रकाश को भी मोड़ देने की ताकत होती है, इसकी तुलना एक ताकतवर ब्लैक होल से "
    "कर सकते हैं। इसके दो मुहाने होंगे — एक तरफ ब्लैक होल जैसी व्यवस्था और दूसरी तरफ "
    "वाइट होल (White hole) जैसी अव्यवस्थित व्यवस्था जो रास्ता खोलेगी।", indent=True
)
add_para(
    "इसे Schwarzschild थ्रोट कहते हैं, जो एक अन्तराल होगा जहाँ 'समय का भंवर' (Time Vortex) "
    "बनेगा। जैसे ब्लैक होल के क्षैतिज घटना (Event Horizon) पर समय ठहर जाता है, वैसे ही "
    "अन्तराल पर भी होगा और वाइट होल समय का भंवर बनायेगा। "
    "यहाँ हम केवल एक सेकंड के 100वें भाग में ही पीछे जा सकते हैं — समय का भूतकाल ऊर्जा "
    "में परिवर्तित हो जायेगा। भविष्य में समय यात्रा केवल ऊर्जा के रूप में की जा सकती है।", indent=True
)

add_heading("2.4 Torsion (मरोड़) का असली अर्थ", level=2)
add_para(
    "भौतिकी में 'Torsion' (मरोड़) इसी समय के भंवर और अन्तराल के घुमाव का गणितीय रूप है। "
    "जब एक ब्रह्माण्ड दूसरे से अन्तराल के माध्यम से जुड़ता है, और दोनों के समय (Time flow) "
    "में अंतर होता है, तो वह अन्तराल अंतरिक्ष-काल (Spacetime) में एक मरोड़ (Twist) "
    "पैदा करता है। Torsion कोई गणितीय कल्पना नहीं है, बल्कि यह दो ब्रह्माण्डों के "
    "बीच समय और ऊर्जा के प्रवाह के कारण उत्पन्न भौतिक भंवर (Physical Vortex) है। "
    "यही वह Torsion है जो बाद में ब्रह्माण्ड के विस्तार (Dark Energy) को प्रभावित करता है।", indent=True
)

page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  NEW CHAPTER 3: GRAVITY DECOUPLING
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 3: Gravity Decoupling और ब्रह्माण्डों का टूटना", level=1)
add_heading("(Gravity Decoupling & Multiverse Dynamics)", level=3)

add_heading("3.1 ब्रह्माण्डों का अलग होना", level=2)
add_para(
    "जब प्रथम ब्रह्माण्ड अपना आकार बदलता है, तो वह दूसरे ब्रह्माण्ड से अन्तराल के "
    "साथ टूट सकता है या दिशा बदल सकता है। अन्तराल से दूर होने पर उनका बंधन (Bond) "
    "अलग हो जायेगा। इसे ही हम Gravity Decoupling (गुरुत्वाकर्षण का अलगाव) कहते हैं।", indent=True
)

add_heading("3.2 Gravity Decoupling का सिद्धांत", level=2)
add_para(
    "जब दो स्पेस एक-दूसरे से अन्तराल के माध्यम से जुड़े होते हैं, तो उनका गुरुत्वाकर्षण "
    "एक-दूसरे को प्रभावित करता है। लेकिन जब ब्रह्माण्ड के तत्वों को खुद ब्रह्माण्ड न "
    "संभाल पाए, तो संकुचन (Contraction) शुरू होता है। इससे समय का बहाव टूटता है और "
    "एक ब्रह्माण्ड का गुरुत्वाकर्षण दूसरे ब्रह्माण्ड से 'Decouple' (स्वतंत्र) हो जाता है। "
    "यही कारण है कि Gravity Decoupling ब्रह्माण्डीय गतिशीलता (Dynamics) का एक अनिवार्य अंग है।", indent=True
)
add_para(
    "एक मुक्त ब्रह्माण्ड खुद संचालक बन सकता है और नए ब्रह्माण्ड के साथ जुड़ सकता है, "
    "जिससे भौतिक नियमों का पालन समय की बड़ी इकाई से होने लगेगा।", indent=True
)

add_heading("3.3 महाविस्फोट और t=0", level=2)
add_para(
    "टकराने की स्थिति: यदि दो अलग-अलग दिशा से आते मुक्त ब्रह्माण्ड आपस में टकराएं, "
    "तो महाविस्फोट होगा। यहाँ समय t=0 हो जायेगा, और एक नए ब्रह्माण्ड की शुरुआत होगी। "
    "t=0 पर अनंत ऊर्जा का निर्माण होगा जो अनंतता में समा जाएगी और एक कृष्ण जगह "
    "(Black void) का निर्माण करेगी। फिर उसी खाली स्पेस में प्राथमिक कणों से तत्वों "
    "का निर्माण होगा।", indent=True
)
add_para(
    "इसलिए हमें यह कभी ज्ञात नहीं हो पायेगा कि अब तक कितने बिग बैंग हुए, "
    "कितने ब्रह्माण्ड विलय हुए और कितने मुक्त। हमारा ब्रह्माण्ड एक स्पेस में बना हुआ है "
    "और यह चारों तरफ के अन्तराल को पार करने की दिशा में फैल रहा है।", indent=True
)

page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  OLD CHAPTERS (SHIFTED TO 4-11)
# ══════════════════════════════════════════════════════════════════════════════
add_heading("अध्याय 4: आधुनिक ब्रह्माण्ड विज्ञान की संकट", level=1)
add_para("यहाँ से हम इस दार्शनिक आधार को गणित और आधुनिक भौतिकी से जोड़ते हैं।", indent=True)
add_para("ΛCDM मॉडल, Hubble Tension और S8 Tension की समस्या...", indent=True)

add_heading("अध्याय 5: MMT — संशोधित माप सिद्धान्त", level=1)
add_para("Modified Measure Theory और Torsion का गणितीय आधार...", indent=True)
add_equation("S_MMT = ∫ Φ(φ) · [R / (2κ²) + L_m] · d⁴x + ∫ √(-g) · L_BEC · d⁴x")

add_heading("अध्याय 6: BEC — बोस-आइंस्टाइन संघनन", level=1)
add_para("Ultralight Bose-Einstein Condensate और Interval ΔL का गणित...", indent=True)

add_heading("अध्याय 7: रामानुजन और शून्य ऊर्जा की समस्या", level=1)
add_para("Cosmological Horizon, Black Hole Thermodynamics और Ramanujan Partition...", indent=True)

add_heading("अध्याय 8: Grand Unified Action — महान एकीकृत क्रिया", level=1)
add_para("Paper 1 (Philosophy/MMT/BEC) और Paper 2 (Ramanujan) का मिलन...", indent=True)

add_heading("अध्याय 9: हबल तनाव — एक रहस्य", level=1)
add_para("CMB vs Local Distance ladder...", indent=True)

add_heading("अध्याय 10: RBIC से हबल तनाव का समाधान", level=1)
add_para("Jeans Scale transition, LSS, and BRB Dark energy activation...", indent=True)

add_heading("अध्याय 11: MCMC — डेटा से प्रमाण", level=1)
add_para("1679 data points, Pantheon, DESI, Planck...", indent=True)

page_break()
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


output_path = r"D:\research\RBIC_Book\RBIC_Theory_Book_Extended.docx"
doc.save(output_path)
print(f"Book saved: {output_path}")
