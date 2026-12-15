
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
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

def add_heading(text, level=1, color=None):
    """level 1=chapter, 2=section, 3=subsection"""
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
    """Shaded info box using a bordered paragraph"""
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

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(30)
run = p.add_run(
    "यह पुस्तक RBIC फ्रेमवर्क के चार शोधपत्रों पर आधारित है।\n"
    "इसका उद्देश्य जटिल भौतिकी के सिद्धान्तों को सरल हिन्दी में समझाना है।"
)
run.font.size = Pt(11)
run.font.name = 'Calibri'
run.font.color.rgb = RGBColor(80,80,80)
run.italic = True

page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CONTENTS PAGE
# ══════════════════════════════════════════════════════════════════════════════

add_title("विषय-सूची", size=20, space_before=10, space_after=16)

toc = [
    ("प्रस्तावना", "Why this book?"),
    ("अध्याय 1: आधुनिक ब्रह्माण्ड विज्ञान की संकट", "The Crisis in Modern Cosmology"),
    ("अध्याय 2: ज्यामितीय व्यवधान — Torsion (मरोड़)", "What is Torsion?"),
    ("अध्याय 3: MMT — संशोधित माप सिद्धान्त", "Modified Measure Theory"),
    ("अध्याय 4: BEC — बोस-आइंस्टाइन संघनन", "Bose-Einstein Condensate"),
    ("अध्याय 5: RBIC का जन्म — Interval Δ L का उदय", "The Birth of RBIC"),
    ("अध्याय 6: रामानुजन और शून्य ऊर्जा की समस्या", "Ramanujan & Vacuum Catastrophe"),
    ("अध्याय 7: Grand Unified Action — महान एकीकृत क्रिया", "The Grand Unified Action"),
    ("अध्याय 8: हबल तनाव — एक रहस्य", "The Hubble Tension Mystery"),
    ("अध्याय 9: RBIC से हबल तनाव का समाधान", "Hubble Tension Resolution"),
    ("अध्याय 10: MCMC — डेटा से प्रमाण", "MCMC Observational Proof"),
    ("अध्याय 11: S₈ तनाव और RBIC", "S8 Tension"),
    ("अध्याय 12: भविष्यवाणियाँ और परीक्षण", "Predictions & Tests"),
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
    "(RBIC) — को समझेंगे। यह ढाँचा चार शोधपत्रों पर आधारित है जो निम्नलिखित क्रम में "
    "एक-दूसरे से जुड़े हैं:", indent=True
)
add_bullet("शोधपत्र 1: BEC और MMT के माध्यम से Interval ΔL का उदय")
add_bullet("शोधपत्र 2: रामानुजन सूत्र से शून्य ऊर्जा (Vacuum Energy) का नियमन")
add_bullet("शोधपत्र 3: Grand Unified Action और MCMC से प्रमाण")
add_bullet("शोधपत्र 4: हबल तनाव का RBIC से समाधान")

add_para(
    "प्रत्येक अध्याय में हम पहले बुनियादी अवधारणाओं को एक रेलगाड़ी जैसी कहानी से "
    "समझेंगे, फिर असली गणित और भौतिकी की ओर बढ़ेंगे। हिन्दी में तकनीकी शब्द "
    "अंग्रेजी में भी लिखे जाएंगे ताकि भ्रम न हो।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 1
# ══════════════════════════════════════════════════════════════════════════════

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

add_heading("अध्याय 4: आधुनिक ब्रह्माण्ड विज्ञान की संकट", level=1)
add_heading("(The Crisis in Modern Cosmology)", level=3)

add_heading("1.1  ΛCDM — मानक मॉडल क्या है?", level=2)
add_para(
    "जब भी हम ब्रह्माण्ड को समझने की बात करते हैं, तो वैज्ञानिक एक मॉडल का सहारा लेते हैं "
    "जिसे ΛCDM कहा जाता है। यहाँ Λ (Lambda) का अर्थ है Dark Energy (अंधेरी ऊर्जा) — "
    "वह रहस्यमयी शक्ति जो ब्रह्माण्ड के विस्तार को तेज कर रही है। CDM का अर्थ है "
    "Cold Dark Matter — वह अदृश्य पदार्थ जिसे हम देख नहीं सकते लेकिन जिसका गुरुत्वाकर्षण "
    "प्रभाव हम महसूस करते हैं।", indent=True
)
add_para(
    "यह मॉडल बहुत सफल रहा है। बड़े धमाके (Big Bang) से लेकर आज तक के ब्रह्माण्ड के "
    "विकास को यह काफी अच्छे से समझाता है। लेकिन जैसे-जैसे हमारे दूरबीन और उपकरण "
    "अधिक सटीक होते गए, इस मॉडल में दरारें दिखने लगीं।", indent=True
)

add_heading("1.2  तीन बड़ी समस्याएं", level=2)

add_heading("समस्या 1: Cosmological Constant Problem (ब्रह्माण्डीय स्थिरांक की समस्या)", level=3)
add_para(
    "क्वांटम भौतिकी (Quantum Physics) कहती है कि खाली स्थान (Vacuum) में भी ऊर्जा होती है "
    "— इसे Zero-Point Energy या Vacuum Energy कहते हैं। जब हम इस ऊर्जा की गणना करते हैं, "
    "तो यह हमारे ब्रह्माण्ड में जो Dark Energy देखी गई है, उससे 10¹²⁰ (एक के बाद 120 शून्य!) "
    "गुना अधिक निकलती है।", indent=True
)
add_box(
    "उपमा: मान लीजिए आपने एक कमरे का तापमान मापा और थर्मामीटर ने 25°C दिखाया। "
    "लेकिन Physics का theory कहे कि तापमान 25 × 10¹²⁰ °C होना चाहिए। "
    "यह उतनी ही बड़ी गलती है — और यही Cosmological Constant Problem है।",
    title="उपमा से समझें"
)

add_heading("समस्या 2: Hubble Tension (हबल तनाव)", level=3)
add_para(
    "हबल स्थिरांक (H₀) वह संख्या है जो बताती है कि ब्रह्माण्ड कितनी तेजी से फैल रहा है। "
    "इसे दो अलग-अलग तरीकों से मापा गया:", indent=True
)
add_bullet("प्रारंभिक ब्रह्माण्ड से (CMB — Cosmic Microwave Background): H₀ ≈ 67.4 km/s/Mpc")
add_bullet("आज के स्थानीय ब्रह्माण्ड से (Cepheid तारों की दूरी): H₀ ≈ 73.0 km/s/Mpc")
add_para(
    "दोनों मापों में 5.1σ (sigma) का अंतर है — जिसका मतलब है कि यह अंतर आकस्मिक नहीं "
    "बल्कि वास्तविक है। यह विज्ञान की एक बड़ी पहेली है।", indent=True
)
add_box(
    "उपमा: मान लीजिए आप रेलगाड़ी की रफ्तार दो तरह से मापते हैं — एक बार स्टेशन से "
    "छोड़ते समय, एक बार 100 km बाद। दोनों बार अलग-अलग रफ्तार मिले। "
    "क्या रेलगाड़ी की रफ्तार बदल गई, या मापने का तरीका गलत है? यही हबल तनाव है।",
    title="रेलगाड़ी की उपमा"
)

add_heading("समस्या 3: S₈ Tension (संरचना वृद्धि का तनाव)", level=3)
add_para(
    "S₈ एक संख्या है जो बताती है कि ब्रह्माण्ड में पदार्थ कितना 'गुच्छा' (Clumped) "
    "बना रहा है। CMB के अनुसार पदार्थ अधिक गुच्छा होना चाहिए था, लेकिन कमजोर गुरुत्वाकर्षण "
    "लेंसिंग (Weak Gravitational Lensing) के प्रयोग बताते हैं कि यह कम है। "
    "यह भी एक ~2-3σ तनाव है।", indent=True
)

add_para(
    "ये तीनों समस्याएं मिलकर यह संकेत देती हैं कि ΛCDM अधूरा है और भौतिकी में कुछ "
    "नया जोड़ने की जरूरत है। RBIC इसी जरूरत को पूरा करने का प्रयास है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 2: TORSION
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 5: ज्यामितीय व्यवधान — Torsion का गणित", level=1)
add_heading("(What is Torsion and Why Does it Matter?)", level=3)

add_heading("2.1  सामान्य सापेक्षता और ज्यामिति", level=2)
add_para(
    "आइंस्टाइन की सामान्य सापेक्षता (General Relativity — GR) कहती है कि गुरुत्वाकर्षण "
    "कोई बल नहीं है, बल्कि यह अंतरिक्ष-काल (Spacetime) की वक्रता (Curvature) है।", indent=True
)
add_box(
    "कल्पना करें कि ब्रह्माण्ड एक बड़ी रबर की चादर है। जब आप उस पर एक भारी गेंद "
    "(जैसे सूर्य) रखते हैं, तो चादर मुड़ जाती है। यही मुड़न वक्रता (Curvature) है। "
    "और छोटी गेंदें (ग्रह) इस मुड़ी हुई चादर पर चलती हुई गोल रास्ता अपनाती हैं — "
    "यही गुरुत्वाकर्षण है।",
    title="रबर की चादर की उपमा"
)

add_heading("2.2  Torsion क्या है?", level=2)
add_para(
    "सामान्य GR में अंतरिक्ष-काल की वक्रता को एक mathematical quantity से दर्शाया जाता है "
    "जिसे Riemann Tensor कहते हैं। इस गणित में एक धारणा है: Levi-Civita Connection — "
    "जिसका मतलब है कि connection symmetric है, यानी Torsion = 0।", indent=True
)
add_para(
    "लेकिन क्या होगा यदि Torsion = 0 की यह धारणा हटा दी जाए? तब अंतरिक्ष-काल में एक "
    "अतिरिक्त 'मरोड़' (Twist) आ जाती है। इसे ही Torsion कहते हैं।", indent=True
)
add_box(
    "उपमा: एक सीधी रस्सी की कल्पना करें। यदि आप उसे मरोड़ें, तो रस्सी के हर बिन्दु "
    "पर एक additional spin आ जाता है। ब्रह्माण्ड में Torsion ठीक ऐसा ही करती है — "
    "अंतरिक्ष-काल की ज्यामिति में एक अतिरिक्त 'घुमाव' जोड़ती है।",
    title="मरोड़ी रस्सी की उपमा"
)

add_heading("2.3  Torsion क्यों महत्वपूर्ण है?", level=2)
add_para(
    "RBIC में Torsion एक विशेष भूमिका निभाती है। जब MMT (Modified Measure Theory) के "
    "dynamic measure field (Φ) और standard Riemannian volume element (√-g) के बीच "
    "mismatch होता है, तो यह mismatch automatically Torsion पैदा करती है।", indent=True
)
add_para(
    "और यही Torsion Dark Energy की तरह काम करती है — वह शक्ति जो ब्रह्माण्ड के "
    "विस्तार को तेज कर रही है। इस प्रकार RBIC में Dark Energy कोई मनमाना parameter "
    "नहीं है, बल्कि ज्यामिति का स्वाभाविक परिणाम है।", indent=True
)

add_heading("2.4  Mathematical Form", level=2)
add_para("RBIC में Torsion tensor इस प्रकार उत्पन्न होती है:")
add_equation(
    "∇^(Γ)_λ [Φ(Ψ_I) · g^(μν)] = 0"
)
add_para(
    "जब Φ ≠ √-g होता है (यानी dynamic measure standard volume से अलग हो), "
    "तो Γ (connection) अब Levi-Civita connection नहीं रहता। इसके बजाय यह एक "
    "conformal rescaling बन जाता है जो Torsion को non-zero करती है:", indent=True
)
add_equation(
    "T^λ_(μν) ≠ 0   जब   Φ ≠ √-g"
)
add_para(
    "यह Torsion ही dynamical dark energy का स्रोत बन जाती है। RBIC की यही "
    "सबसे बड़ी सुंदरता है — Torsion को ऊपर से नहीं थोपा गया, बल्कि यह theory "
    "से naturally निकलती है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 3: MMT
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 6: MMT — संशोधित माप सिद्धान्त", level=1)
add_heading("(Modified Measure Theory — MMT)", level=3)

add_heading("3.1  Standard General Relativity में Action क्या होता है?", level=2)
add_para(
    "भौतिकी में, किसी भी theory को describe करने का सबसे elegant तरीका है Action। "
    "Action एक mathematical expression होता है जिसे minimize करने पर हमें equations "
    "of motion मिलती हैं। GR में Einstein-Hilbert Action इस प्रकार है:", indent=True
)
add_equation(
    "S_GR = ∫ √(-g) · [R / (2κ²) + L_m] · d⁴x"
)
add_para(
    "यहाँ:",
)
add_bullet("√(-g) = spacetime volume element (standard Riemannian)")
add_bullet("R = Ricci scalar (curvature)")
add_bullet("κ² = 8πG (Newton's gravitational constant)")
add_bullet("L_m = matter Lagrangian")

add_heading("3.2  MMT में क्या बदलाव आया?", level=2)
add_para(
    "Dr. Guendelman और उनके साथियों ने, और बाद में Dr. Sur ने, एक क्रांतिकारी विचार "
    "दिया: √(-g) को एक dynamic field Φ से बदल दो। यह Φ spacetime geometry के साथ "
    "evolve करता है — यह एक fixed number नहीं बल्कि एक जीवित field है।", indent=True
)
add_equation(
    "S_MMT = ∫ Φ(φ) · [R / (2κ²) + L_m] · d⁴x + ∫ √(-g) · L_BEC · d⁴x"
)
add_para(
    "यहाँ Φ(φ) चार auxiliary scalar fields φ_a (a=1,2,3,4) से बनता है:", indent=True
)
add_equation(
    "Φ = ε^(μνρσ) · ∂_μφ₁ · ∂_νφ₂ · ∂_ρφ₃ · ∂_σφ₄"
)

add_box(
    "उपमा: मान लीजिए आप किसी नक्शे पर क्षेत्रफल माप रहे हैं। Standard GR में "
    "scale fixed है (हमेशा 1 cm = 1 km)। लेकिन MMT में scale dynamic है — "
    "नक्शे का scale हर जगह अलग हो सकता है और physics के अनुसार बदलता है। "
    "यह अंतर ही Φ और √-g के बीच का अंतर है।",
    title="Dynamic Scale की उपमा"
)

add_heading("3.3  MMT की समस्या — Physical Origin", level=2)
add_para(
    "MMT mathematically बहुत elegant है और कई cosmological problems को solve करती है। "
    "लेकिन इसकी एक बड़ी कमज़ोरी थी: यह measure field Φ (या उसके auxiliary scalars φ) "
    "physically क्या हैं? यह theory में ऊपर से डाला गया था — बिना किसी physical "
    "justification के।", indent=True
)
add_para(
    "RBIC Paper 1 इसी सवाल का जवाब देता है। और जवाब है: Φ field एक Bose-Einstein "
    "Condensate का macroscopic wavefunction है।", indent=True
)

add_heading("3.4  Palatini Formalism", level=2)
add_para(
    "RBIC में हम Palatini formulation का उपयोग करते हैं। इसमें metric g_μν और connection "
    "Γ^λ_μν को independent variables माना जाता है। इसका मतलब है कि connection को metric "
    "से derive नहीं किया जाता — दोनों अलग-अलग vary होते हैं।", indent=True
)
add_para(
    "Action को Γ के साथ vary करने पर:", indent=True
)
add_equation(
    "∂S/∂Γ = 0  →  ∇^(Γ)_λ [Φ · g^(μν)] = 0"
)
add_para(
    "यही equation Torsion को जन्म देती है जैसा Chapter 2 में बताया गया।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 4: BEC
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 7: BEC — बोस-आइंस्टाइन संघनन", level=1)
add_heading("(Bose-Einstein Condensate — The Physical Foundation)", level=3)

add_heading("4.1  क्वांटम सांख्यिकी — Bosons और Fermions", level=2)
add_para(
    "प्रकृति में सभी कण (particles) दो प्रकार के होते हैं:", indent=True
)
add_bullet("Fermions: जैसे इलेक्ट्रॉन, प्रोटॉन, न्यूट्रॉन — ये Pauli Exclusion Principle मानते हैं (एक state में एक ही कण)")
add_bullet("Bosons: जैसे फोटॉन (प्रकाश), हिग्स बोसॉन — ये एक ही quantum state में एक साथ रह सकते हैं")

add_heading("4.2  BEC क्या है?", level=2)
add_para(
    "जब Bosonic कणों को बहुत कम तापमान पर लाया जाता है, तो एक अद्भुत phenomenon होती है: "
    "सभी कण एक ही quantum state में 'गिर' जाते हैं। यह सब मिलकर एक single macroscopic "
    "quantum entity बन जाते हैं जिसे BEC कहते हैं।", indent=True
)
add_box(
    "उपमा: कल्पना करें हजारों लोग किसी स्टेडियम में अलग-अलग बैठे हैं और अलग-अलग "
    "गाने गुनगुना रहे हैं। यह सामान्य gas की तरह है। अब BEC वह स्थिति है जब "
    "सभी लोग एक साथ एक ही गाना, एक ही सुर में गाने लगें — पूरा stadium एक "
    "single voice बन जाए। यही BEC है।",
    title="Stadium की उपमा"
)

add_heading("4.3  Cosmological BEC — ब्रह्माण्डीय संघनन", level=2)
add_para(
    "RBIC में हम मानते हैं कि ब्रह्माण्ड बहुत हल्के (ultralight) bosonic कणों से भरा है। "
    "इनका mass m ≈ 10⁻²² eV होता है (Fuzzy Dark Matter या Axions)। ये कण इतने हल्के "
    "हैं कि इनकी quantum wavelength बहुत बड़ी होती है — cosmological scale तक!", indent=True
)
add_para(
    "इतने cosmological scales पर ये कण मिलकर एक macroscopic BEC बनाते हैं जिसका "
    "एक single macroscopic wavefunction Ψ_I होता है। यह wavefunction पूरे ब्रह्माण्ड "
    "में फैला होता है।", indent=True
)

add_heading("4.4  RBIC का Key Insight: Φ ≡ Ψ_I", level=2)
add_para(
    "अब आता है RBIC का सबसे महत्वपूर्ण विचार। MMT में एक phenomenological field Φ था "
    "जिसका physical meaning अस्पष्ट था। RBIC कहता है:", indent=True
)
add_box(
    "MMT का measure field Φ = Cosmological BEC का macroscopic wavefunction Ψ_I\n\n"
    "          φ  ≡  Ψ_I\n\n"
    "यह एक isomorphism (समरूपता) है — दोनों mathematically identical हैं!",
    title="RBIC का Core Identity"
)
add_para(
    "इस identification से MMT को एक concrete physical reality मिलती है। "
    "Φ अब कोई abstract mathematical trick नहीं रहा — यह एक real physical field है "
    "जो ब्रह्माण्ड में actually मौजूद है।", indent=True
)

add_heading("4.5  Compton Wavelength — Interval का जन्म", level=2)
add_para(
    "BEC के कणों की एक fundamental property होती है: Compton Wavelength। "
    "यह वह scale है जिस पर quantum effects dominant होते हैं:", indent=True
)
add_equation(
    "λ_C = ℏ / (m_eff · c)"
)
add_para(
    "यहाँ m_eff BEC कणों का effective mass है। RBIC में यह Compton Wavelength ही "
    "वह fundamental geometric scale बन जाती है जिसे हम 'Interval ΔL' कहते हैं।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 5: INTERVAL
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 8: RBIC का जन्म — Interval ΔL का उदय", level=1)
add_heading("(The Birth of RBIC — The Geometric Interval)", level=3)

add_heading("5.1  Interval क्या है?", level=2)
add_para(
    "RBIC का नाम ही 'Interval Cosmology' है। यह Interval (ΔL) एक fundamental geometric "
    "scale है जो ब्रह्माण्ड की ज्यामिति में built-in है। यह BEC के Compton Wavelength "
    "से emerge होता है:", indent=True
)
add_equation(
    "ΔL ≡ λ_C = ℏ / (m_eff · c)"
)

add_box(
    "रेलगाड़ी की उपमा: मान लीजिए रेलगाड़ी (universe) पटरियों पर चल रही है। "
    "प्रत्येक पटरी का segment एक निश्चित length का है — यही ΔL है। "
    "रेलगाड़ी इन segments के हिसाब से ही चलती है — continuous नहीं।\n\n"
    "ΔL वह fundamental 'unit of space' है जिस पर BEC field properly defined है।",
    title="रेलगाड़ी और Track Segments"
)

add_heading("5.2  क्या ΔL Lorentz Invariance तोड़ता है?", level=2)
add_para(
    "यह एक बहुत महत्वपूर्ण सवाल है। यदि spacetime में कोई fixed smallest scale हो, "
    "तो वह Lorentz symmetry को तोड़ सकती है — जो Einstein की special relativity के "
    "विरुद्ध होगा। इसे Lorentz Invariance Violation (LIV) कहते हैं।", indent=True
)
add_para(
    "RBIC का जवाब: ΔL एक static, rigid lattice नहीं है। यह BEC condensate की "
    "एक fluid property है। जब condensate flow करता है, ΔL भी उसके साथ बदलता है। "
    "ठीक जैसे CMB की वजह से एक preferred cosmic rest frame है, लेकिन यह Special "
    "Relativity नहीं तोड़ता।", indent=True
)

add_heading("5.3  Observational Proof — LIV Constraints", level=2)
add_para("Paper 1 में दो प्रमुख observational tests दिए गए हैं:", indent=True)

add_heading("Test 1: LVK Gravitational Wave Data", level=3)
add_para(
    "GW170817 (Gravitational Wave event) और उसके साथ आए GRB 170817A gamma-ray burst "
    "के बीच time difference केवल 1.74 seconds था — जबकि दोनों 130 million lightyears "
    "की दूरी से आए। इससे साबित हुआ:", indent=True
)
add_equation(
    "|c_GW/c - 1| ≤ 10⁻¹⁵"
)
add_para(
    "यानी gravitational waves और light की speed virtually identical है। RBIC का fluid "
    "interval इस bound को आसानी से satisfy करता है।", indent=True
)

add_heading("Test 2: Fermi-LAT High Energy Photons", level=3)
add_para(
    "Fermi-LAT telescope ने billions of lightyears से आए high-energy photons की "
    "simultaneity (एक साथ आना) check किया। यदि spacetime में कोई rigid discretization "
    "होती, तो high-energy photons late पहुँचते। लेकिन ऐसा नहीं हुआ।", indent=True
)
add_para(
    "RBIC का fluid ΔL इन सभी constraints को elegantly satisfy करता है। "
    "यह local Lorentz symmetry को नहीं तोड़ता — केवल cosmological background को "
    "modify करता है।", indent=True
)

add_heading("5.4  Unified Action — Final Form (Paper 1)", level=2)
add_para("Paper 1 का Grand Result — Unified MMT-BEC Action:", indent=True)
add_equation(
    "S = ∫ Φ(Ψ_I) · [R(g,Γ)/(2κ²) + L_m] · d⁴x\n"
    "  + ∫ √(-g) · [-½ g^μν ∂_μΨ_I ∂_νΨ_I - V(Ψ_I)] · d⁴x"
)
add_para(
    "इस Action को vary करने पर जो modified Einstein equations मिलती हैं वे हैं:", indent=True
)
add_equation(
    "G_μν(Γ) = κ² [T^(m)_μν + χ⁻¹ · T^(BEC)_μν]"
)
add_para(
    "जहाँ χ ≡ Φ(Ψ_I)/√(-g) वह mismatch factor है जो Torsion और Dark Energy "
    "दोनों को drive करता है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 6: RAMANUJAN
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 9: रामानुजन और शून्य ऊर्जा की समस्या", level=1)
add_heading("(Ramanujan & The Vacuum Catastrophe — Paper 2)", level=3)

add_heading("6.1  Vacuum Energy Problem — फिर से", level=2)
add_para(
    "Chapter 1 में हमने Cosmological Constant Problem का ज़िक्र किया था। अब हम उसे "
    "गहराई से समझते हैं।", indent=True
)
add_para(
    "Quantum Field Theory (QFT) कहती है कि प्रत्येक quantum field अपने ground state में "
    "भी energy रखती है। इसे Zero-Point Energy कहते हैं। सभी fields की यह energy जोड़ें:", indent=True
)
add_equation(
    "ρ_vac(QFT) = ∫ ½ℏω d³k   →   ∞  (Planck scale पर cut-off करें तो ≈ M_Pl⁴)"
)
add_para(
    "लेकिन observe की गई Dark Energy:", indent=True
)
add_equation(
    "ρ_vac(observed) ≈ 10⁻¹²⁰ × M_Pl⁴"
)
add_para(
    "यह 10¹²⁰ का अंतर physics की सबसे बड़ी विफलता है!", indent=True
)

add_heading("6.2  रामानुजन का Partition Formula", level=2)
add_para(
    "Srinivasa Ramanujan — एक Indian mathematical genius — ने 1918 में G.H. Hardy के साथ "
    "मिलकर Partition Function का एक asymptotic formula derive किया। Partition Function p(n) "
    "बताता है कि n को कितने तरीकों से positive integers के sum के रूप में लिखा जा सकता है।", indent=True
)
add_equation(
    "p(n) ≈ (1/(4n√3)) · exp(π√(2n/3))"
)
add_para(
    "उदाहरण: p(4) = 5 क्योंकि 4 = 4 = 3+1 = 2+2 = 2+1+1 = 1+1+1+1", indent=True
)
add_para(
    "String Theory में यह formula black hole के microstates गिनने के लिए use होता है। "
    "RBIC का genius यह है कि इसे cosmological horizon पर apply किया।", indent=True
)

add_heading("6.3  Cosmological Horizon = Inverted Black Hole", level=2)
add_para(
    "Paper 2 का core idea यह है: ब्रह्माण्ड का Apparent Horizon thermodynamically "
    "एक Black Hole horizon के समान है। Gibbons और Hawking ने 1977 में prove किया था "
    "कि cosmological horizon Gibbons-Hawking temperature emit करता है:", indent=True
)
add_equation(
    "T_H = ℏH / (2π k_B)"
)
add_para(
    "तो यदि Black Hole के microstates Ramanujan से गिने जाते हैं, "
    "तो Cosmological Horizon के microstates भी Ramanujan से गिने जाने चाहिए! "
    "यही Paper 2 का मुख्य तर्क है।", indent=True
)
add_box(
    "उपमा: एक बड़े कमरे (ब्रह्माण्ड) की walls (horizon) और एक छोटे कमरे (black hole) "
    "की walls — दोनों same thermodynamic rules follow करती हैं। "
    "तो दोनों के लिए microstate counting एक ही formula से होनी चाहिए।",
    title="कमरे की दीवारों की उपमा"
)

add_heading("6.4  Steepest Descent Method — Regularization", level=2)
add_para(
    "Paper 2 में Vacuum Energy को इस प्रकार define किया जाता है:", indent=True
)
add_equation(
    "⟨ρ_vac⟩ = (1/Z) ∫₀^∞ E · ρ(E) · p(E) · e^(-E/k_B T_H) dE"
)
add_para("Exponent का form:", indent=True)
add_equation(
    "f(E) = π√(2E/3M_*) - E/(k_B T_H)"
)
add_para(
    "Saddle-point (steepest descent) method से f'(E₀) = 0 solve करने पर:", indent=True
)
add_equation(
    "E₀ = ℏ²H² / (24π²M_*)"
)
add_para("इस E₀ पर f का मान:", indent=True)
add_equation(
    "f(E₀) = -π²ℏH / (12M_*)"
)
add_para(
    "यह negative exponential है! इसका मतलब है Vacuum Energy diverge नहीं होती — "
    "बल्कि exponentially suppress होती है। यही Paper 2 का main result है।", indent=True
)

add_heading("6.5  Ramanujan-Bose Constant — B_RB(z)", level=2)
add_para(
    "Saddle-point calculation से जो running coupling (चलता हुआ स्थिरांक) निकलता है "
    "वह है Ramanujan-Bose Constant:", indent=True
)
add_equation(
    "B_RB(z) ∝ (1/M_*²) · exp(-π²ℏH(z)/M_*)"
)
add_para(
    "यह constant दो महत्वपूर्ण properties रखता है:", indent=True
)
add_bullet("Early universe में: H बहुत बड़ा था → exponent बहुत negative → B_RB ≈ 0 (Dark Energy suppress)")
add_bullet("Today: H = H₀ (छोटा) → exponent कम negative → B_RB activate होता है")
add_para(
    "यह automatically Dynamic Dark Energy का समाधान देता है — बिना किसी manual tuning के!", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 7: GRAND UNIFIED ACTION
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 10: Grand Unified Action — महान एकीकृत क्रिया", level=1)
add_heading("(Synthesis of Paper 1 + Paper 2 — Paper 3)", level=3)

add_heading("7.1  Paper 3 का उद्देश्य", level=2)
add_para(
    "Paper 1 ने हमें Physical Foundation दिया: Φ ≡ Ψ_I (MMT = BEC) और Interval ΔL।\n"
    "Paper 2 ने हमें Mathematical Engine दिया: Ramanujan Regularization और B_RB(z)।\n"
    "Paper 3 का काम है इन दोनों को जोड़कर एक Grand Unified Action बनाना और फिर "
    "उसे real cosmological data से test करना।", indent=True
)

add_heading("7.2  Grand Unified RBIC Action", level=2)
add_para("Combined Action इस प्रकार है:", indent=True)
add_equation(
    "S_RBIC = ∫ d⁴x { Φ(Ψ_I) [R(g,Γ)/(2κ²) + L_m]\n"
    "                + √(-g) [L_BEC(Ψ_I) - B_RB(z) · M_Pl²/κ² · R · Ψ_I²] }"
)
add_para(
    "जहाँ Ramanujan-Bose running coupling:", indent=True
)
add_equation(
    "B_RB(z) = (1/M_*²) · exp(-π²ℏH(z)/M_*)"
)

add_heading("7.3  Late-Time Numerical Verification", level=2)
add_para(
    "Paper 3 में एक महत्वपूर्ण calculation है जो यह verify करती है कि theory real "
    "universe से match करती है। आज के H₀ = 67.4 km/s/Mpc पर:", indent=True
)
add_equation(
    "ℏH₀ = 1.4377 × 10⁻³³ eV"
)
add_para("Best-fit mass ratio M_ratio = M*/ℏH₀ ≈ 200. इससे:", indent=True)
add_equation(
    "M_* = 2.8754 × 10⁻³¹ eV"
)
add_para("z=0 पर Ramanujan suppression factor:", indent=True)
add_equation(
    "exp(-π²/200) ≈ 0.95185"
)
add_para("इससे Dark Energy density:", indent=True)
add_equation(
    "Ω_Λ^(RBIC) ≈ 0.684"
)
add_box(
    "यह Planck 2018 का measured value है: Ω_Λ = 0.6841 ± 0.0073\n\n"
    "RBIC ने बिना किसी fine-tuning के, pure mathematics से यही number produce किया। "
    "यह इस framework की सबसे बड़ी सफलता है!",
    title="Monumental Result"
)

add_heading("7.4  Modified Friedmann Equation", level=2)
add_para(
    "Grand Unified Action को vary करने पर जो Modified Friedmann Equation मिलती है:", indent=True
)
add_equation(
    "E(z)² · [1 - (1-Ω_m) · exp(-π²/R · (E(z)-1))] = Ω_m · (1+z)³"
)
add_para(
    "जहाँ E(z) = H(z)/H₀ और R = M_ratio = M*/ℏH₀। यह equation ΛCDM से अलग है — "
    "इसमें exponential correction term है जो dynamical dark energy को represent करता है।", indent=True
)

add_heading("7.5  MCMC Analysis — Real Data से Proof", level=2)
add_para(
    "Paper 3 में emcee sampler (Affine-Invariant Ensemble Sampler) से MCMC analysis "
    "किया गया। Data: Cosmic Chronometer H(z) measurements (32 uncalibrated points)।", indent=True
)
add_bullet("Parameters: {H₀, Ω_m, R}")
add_bullet("32 walkers, 5000 steps")
add_bullet("Gaussian χ² likelihood")
add_para(
    "Result: Model successfully converge हुआ, कोई mathematical singularity नहीं आई, "
    "और parameters physically viable range में रहे। यह prove करता है कि RBIC "
    "data-consistent है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 8: HUBBLE TENSION
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 11: हबल तनाव — एक रहस्य", level=1)
add_heading("(The Hubble Tension Mystery — Setup for Paper 4)", level=3)

add_heading("8.1  H₀ क्या है?", level=2)
add_para(
    "Hubble Constant H₀ वह number है जो बताता है कि 1 Megaparsec (Mpc) की दूरी पर "
    "कोई galaxy किस रफ्तार से हमसे दूर जा रही है। आज की best values:", indent=True
)
add_bullet("CMB-inferred (Planck 2018): H₀ = 67.36 ± 0.54 km/s/Mpc")
add_bullet("Local Distance Ladder (SH0ES/Cepheids): H₀ = 73.04 ± 1.04 km/s/Mpc")
add_bullet("TRGB Method (Freedman 2025): H₀ ≈ 70.4 km/s/Mpc (intermediate)")
add_bullet("JWST 2024-2025: Local measurement confirm है, कोई systematic error नहीं")

add_heading("8.2  Tension कितनी बड़ी है?", level=2)
add_para("Tension को इस प्रकार quantify करते हैं:", indent=True)
add_equation(
    "ΔH₀² = H₀²(local) - H₀²(CMB)\n"
    "      = 73.04² - 67.36²\n"
    "      = 5334.84 - 4537.37\n"
    "      = 797.4 km²/s²/Mpc²"
)
add_para(
    "Statistical significance: 5.1σ (sigma)। Physics में 5σ को 'discovery' माना जाता है। "
    "यह tension 'discovery' level पर है — यह real है, कोई error नहीं।", indent=True
)

add_heading("8.3  क्यों है यह tension?", level=2)
add_para("इसके possible explanations:", indent=True)
add_bullet("Systematic errors: JWST ने 2024-25 में largely rule out किया")
add_bullet("Early Dark Energy: CMB से पहले extra energy था — कुछ support लेकिन incomplete")
add_bullet("Interacting Dark Matter: कोई robust model नहीं बना")
add_bullet("Modified Gravity: कुछ promise लेकिन S₈ tension बढ़ जाता है")
add_bullet("RBIC: Physical mechanism जो three components से solve करता है ← हमारा approach")

add_heading("8.4  RBIC का Key Claim", level=2)
add_box(
    "H₀ tension कोई error नहीं है। यह इस बात का proof है कि universe dynamically "
    "evolve हो रहा है। CMB और local probes दो अलग physical states में universe को "
    "माप रहे हैं:\n\n"
    "• CMB (State 2): Early dense universe, gravity सब कुछ couple कर रहा है\n"
    "• Today (State 3): Late universe, 70% volume voids में, dark energy active\n\n"
    "ये दो different measurements हैं, एक ही चीज़ की नहीं — बल्कि दो "
    "physically distinct quantities की!",
    title="RBIC का मुख्य दावा"
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 9: HUBBLE TENSION RESOLUTION
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 12: RBIC से हबल तनाव का समाधान", level=1)
add_heading("(The Three-Mechanism Resolution — Paper 4)", level=3)

add_heading("9.1  Three States of Universe", level=2)
add_para("RBIC universe को तीन dynamical states में classify करता है:", indent=True)

add_heading("State 1 — Collision/Reset (Rare)", level=3)
add_para(
    "यह एक theoretical regime है जहाँ interval ΔL → 0 हो जाता है। इससे tachyonic "
    "instability होती है और एक cyclic cosmic reset शुरू होता है।", indent=True
)

add_heading("State 2 — Separation (CMB Era, z~1100)", level=3)
add_para(
    "CMB epoch पर: universe बहुत dense था, Jeans length microscopic था (~0.15 Mpc), "
    "gravity सभी scales को couple कर रही थी, और BEC condensate frozen था (α ≈ 0)। "
    "यहाँ H₀(CMB) = 67.4 km/s/Mpc — यह true background rate था।", indent=True
)

add_heading("State 3 — Normal Crossing (Today, z≈0)", level=3)
add_para(
    "आज: matter density 10⁹ गुना कम हो गई, galaxies बन गईं और angular momentum "
    "जमा कर लिया, Jeans scale 100 Mpc से अधिक हो गई (70% volume voids में!), "
    "और BEC dark energy activate हो गई। Local probes इस enhanced expansion को मापते हैं।", indent=True
)

add_heading("9.2  Three Physical Mechanisms", level=2)

add_heading("Mechanism 1: Jeans Scale Transition (62.4%)", level=3)
add_para(
    "Jeans Length वह scale है जिससे छोटे perturbations collapse होते हैं और बड़े "
    "oscillate करते हैं। CMB epoch पर λ_J ≈ 0.15 Mpc था, आज λ_J > 100 Mpc है। "
    "इस transition की वजह से 70% cosmic volume voids में चला गया जो freely expand "
    "कर रहे हैं — जिससे local H₀ effectively higher लगता है।", indent=True
)
add_para("Mathematical form:", indent=True)
add_equation(
    "δ_grav^static(z*) = 3Ω_m(1+z*)³ / [2E²(z*)] - 1 ≈ 0.144"
)
add_equation(
    "ΔH₀²(Jeans) = δ_grav · H₀² · Ω_m · (1+z*)³/E²(z*)  ≈  497.6 km²/s²/Mpc²"
)
add_box("यह अकेले 62.4% tension explain करता है!", title="सबसे बड़ा contribution")

add_heading("Mechanism 2: Large-Scale Structure (1.0%)", level=3)
add_para(
    "Galaxies के बनने के बाद, universe में large-scale structure ने angular momentum "
    "जमा किया। Standard GR में domain-averaged expansion rate Q_D को velocity field की "
    "kinematics से एक contribution मिलता है:", indent=True
)
add_equation(
    "Q_D = (2/3)⟨(θ - ⟨θ⟩)²⟩ - 2⟨σ²⟩ + 2⟨ω²⟩"
)
add_para(
    "CANDELS galaxy survey data से constrain करने पर: Q_D ≈ 7.8 km²/s²/Mpc² (1.0%)", indent=True
)

add_heading("Mechanism 3: BRB Dark Energy Activation (1.7%)", level=3)
add_para(
    "Ramanujan-Bose Condensate का late-time activation directly expansion rate बढ़ाता है।", indent=True
)
add_equation(
    "ΔH₀²(BRB) = α₀ · H₀² ≈ 0.003 × 73² ≈ 13.6 km²/s²/Mpc²"
)

add_heading("9.3  Tension Budget Table", level=2)
add_para("797.4 km²/s²/Mpc² का decomposition:", indent=True)

# Create table
table = doc.add_table(rows=8, cols=4)
table.style = 'Table Grid'
headers = ["Mechanism", "Physical Origin", "Value (km²/s²/Mpc²)", "Fraction"]
for i, h in enumerate(headers):
    cell = table.rows[0].cells[i]
    cell.text = h
    run = cell.paragraphs[0].runs[0]
    run.bold = True
    run.font.name = 'Calibri'
    run.font.size = Pt(10)

rows_data = [
    ("Jeans Scale Transition", "Jeans length (z=1100→0)", "497.6", "62.4%"),
    ("Geometric Interval", "ΔL boundary topology", "74.2", "9.3%"),
    ("BRB Condensate", "α₀ activation", "13.6", "1.7%"),
    ("Large-Scale Structure", "Non-linear velocity field", "7.8", "1.0%"),
    ("RBIC Total Explained", "—", "593.2", "74.4%"),
    ("Unexplained Residual", "Dynamic ΔL, peculiar velocity", "204.2", "25.6%"),
    ("Observed Total ΔH₀²", "—", "797.4", "100%"),
]
for i, row_data in enumerate(rows_data):
    row = table.rows[i+1]
    for j, val in enumerate(row_data):
        row.cells[j].text = val
        run = row.cells[j].paragraphs[0].runs[0]
        run.font.name = 'Calibri'
        run.font.size = Pt(10)
        if i in [4, 6]:
            run.bold = True

doc.add_paragraph()
add_para(
    "RBIC 74.4% tension explain करता है — बाकी 25.6% dynamic ΔL evolution और "
    "peculiar velocities के कारण हैं जो future papers में address होंगे।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 10: MCMC
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 13: MCMC — डेटा से प्रमाण", level=1)
add_heading("(Markov Chain Monte Carlo — Observational Proof)", level=3)

add_heading("10.1  MCMC क्या है?", level=2)
add_para(
    "MCMC (Markov Chain Monte Carlo) एक statistical method है जो किसी theory के parameters "
    "की best values और uncertainties निकालने के लिए उपयोग होता है। यह random sampling "
    "करके posterior distribution निकालता है।", indent=True
)
add_box(
    "उपमा: मान लीजिए आप अँधेरे में एक पहाड़ के शिखर को खोज रहे हैं। "
    "MCMC वह technique है जहाँ आप random steps लेते हैं लेकिन 'ऊपर' जाने वाले steps "
    "prefer करते हैं। धीरे-धीरे आप peak पर पहुँच जाते हैं। "
    "यहाँ 'ऊपर' = higher likelihood of fitting the data।",
    title="पहाड़ खोज की उपमा"
)

add_heading("10.2  Paper 4 का MCMC Setup", level=2)
add_para("Paper 4 में full joint MCMC analysis:", indent=True)
add_bullet("Algorithm: emcee (Affine-Invariant Ensemble Sampler)")
add_bullet("Data: 1679 real-world data points")
add_bullet("  • Pantheon+SH0ES: 1624 Type Ia Supernovae")
add_bullet("  • DESI DR1/DR2 BAO: 34 high-precision points")
add_bullet("  • Planck 2018: 3 CMB distance priors (R, l_a, ω_b)")
add_bullet("  • f σ₈ growth rate: 18 independent measurements")
add_bullet("Parameters: {H₀, Ω_m, α₀, M_ratio}")

add_heading("10.3  MCMC Results", level=2)

table2 = doc.add_table(rows=6, cols=4)
table2.style = 'Table Grid'
h2 = ["Parameter", "ΛCDM", "RBIC (68% CL)", "RBIC (95% CL)"]
for i, h in enumerate(h2):
    c = table2.rows[0].cells[i]
    c.text = h
    c.paragraphs[0].runs[0].bold = True
    c.paragraphs[0].runs[0].font.size = Pt(10)

r2 = [
    ("H₀ [km/s/Mpc]", "67.50 ± 0.62", "67.48 +0.63/-0.61", "[66.26, 68.74]"),
    ("Ω_m", "0.314 ± 0.012", "0.315 +0.013/-0.012", "[0.291, 0.341]"),
    ("α₀", "—", "< 0.0008", "< 0.0031"),
    ("M_ratio", "—", "> 280", "> 340"),
    ("ΔAIC vs ΛCDM", "0", "+3.7", "(Not significant)"),
]
for i, rd in enumerate(r2):
    for j, v in enumerate(rd):
        table2.rows[i+1].cells[j].text = v
        table2.rows[i+1].cells[j].paragraphs[0].runs[0].font.size = Pt(10)

doc.add_paragraph()
add_heading("10.4  Key Validation — DMZ Bound", level=2)
add_para(
    "सबसे महत्वपूर्ण result: MCMC ने α₀ < 0.0031 (95% CL) constrain किया। "
    "यह independently Dabholkar-Murthy-Zagier (DMZ) decomposition से predicted था:", indent=True
)
add_equation(
    "α₀^phys ≤ f_im · ξ₀ ≈ 0.020"
)
add_para(
    "Data constraint (< 0.0031) theory prediction (< 0.020) से consistent है। "
    "यह RBIC की एक independent theoretical prediction का data-driven validation है। "
    "यही scientific proof का असली मतलब है।", indent=True
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 11: S8
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 14: S₈ तनाव और RBIC", level=1)
add_heading("(The Growth of Structure Tension)", level=3)

add_heading("11.1  S₈ Tension क्या है?", level=2)
add_para(
    "S₈ ≡ σ₈ √(Ω_m/0.3) एक dimensionless parameter है जो बताता है कि universe में "
    "matter कितना clumped (गुच्छा बना हुआ) है। CMB से predicted value:", indent=True
)
add_equation(
    "S₈^(CMB) ≈ 0.832 ± 0.013"
)
add_para("Weak Lensing surveys से measured value:", indent=True)
add_equation(
    "S₈^(WL) ≈ 0.771 ± 0.027  (KiDS-1000)"
)
add_para(
    "यह ~2-3σ discrepancy है। CMB suggest करता है कि universe में matter अधिक "
    "clumped होना चाहिए था, लेकिन weak lensing कहता है कि कम है।", indent=True
)

add_heading("11.2  RBIC का Mechanism", level=2)
add_para(
    "RBIC में BEC condensate activate होने के बाद G_eff(z) (effective gravitational "
    "coupling) reduce हो जाता है। कम gravity → कम structure growth। इसलिए:", indent=True
)
add_equation(
    "S₈^(RBIC) = 0.791 ± 0.018"
)
add_para(
    "यह value ΛCDM के 0.832 से कम है और weak lensing के 0.771 के करीब है। "
    "RBIC S₈ tension को simultaneously resolve करता है बिना H₀ tension को worsen किए।", indent=True
)
add_box(
    "RBIC एकमात्र ऐसा framework है जो H₀ tension और S₈ tension दोनों को एक ही "
    "physical mechanism से address करता है — BEC Dark Energy का dynamic activation।",
    title="Double Resolution"
)
page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  CHAPTER 12: PREDICTIONS
# ══════════════════════════════════════════════════════════════════════════════

add_heading("अध्याय 15: भविष्यवाणियाँ और परीक्षण", level=1)
add_heading("(Falsifiable Predictions of RBIC)", level=3)

add_heading("12.1  Science में Prediction क्यों जरूरी है?", level=2)
add_para(
    "एक सच्ची scientific theory केवल past data को fit नहीं करती — वह future "
    "observations की predictions करती है जो गलत साबित हो सकें। इसे Falsifiability "
    "कहते हैं। RBIC ने तीन clear predictions की हैं:", indent=True
)

add_heading("Prediction 1: Dynamic Dark Energy", level=2)
add_equation(
    "w_eff(z=0.5) ≈ -0.97 ± 0.03"
)
add_para(
    "Standard ΛCDM में w = -1 (constant)। RBIC में w थोड़ा -1 से अधिक (less negative) "
    "होगा z=0.5 पर। यह DESI Year-3 survey से test होगा। यदि DESI यह confirm करे "
    "तो RBIC strongly validated होगा।", indent=True
)

add_heading("Prediction 2: Anisotropic Hubble Flow", level=2)
add_equation(
    "δH₀ ≈ 1.7 km/s/Mpc (CMB bulk flow direction में dipole)"
)
add_para(
    "Geometric interval ΔL एक slight anisotropy introduce करेगी Hubble flow में। "
    "यह Rubin Observatory (LSST) और Euclid से test होगा।", indent=True
)

add_heading("Prediction 3: Condensate Oscillation Signature", level=2)
add_para(
    "BEC field Ψ_I एक characteristic timescale τ ~ 1/(α₀ H₀) पर oscillate करेगा। "
    "α₀ ~ 10⁻³ के लिए यह slowly-varying dark energy equation of state देगा:", indent=True
)
add_equation(
    "δw ~ α₀  (amplitude of oscillation)"
)
add_para(
    "यह Stage-IV surveys जैसे Euclid और Roman Space Telescope से detectable होगा।", indent=True
)

page_break()

# ══════════════════════════════════════════════════════════════════════════════
#  UPSANHAR
# ══════════════════════════════════════════════════════════════════════════════

add_heading("उपसंहार — एक पूरी यात्रा", level=1)
add_heading("(Conclusion — The Complete Journey)", level=3)

add_para(
    "हमने एक लंबी intellectual यात्रा तय की है। आइए एक बार सब कुछ एक नज़र में देखें:", indent=True
)

add_box(
    "📌 Paper 1 (Foundation):\n"
    "   MMT का Φ field = BEC का Ψ_I wavefunction\n"
    "   → Interval ΔL = BEC Compton wavelength\n"
    "   → Torsion = Φ और √-g के mismatch से\n"
    "   → Lorentz Invariance safe (fluid, not rigid)\n\n"
    "📌 Paper 2 (Math Engine):\n"
    "   Cosmological horizon = Inverted Black Hole\n"
    "   → Ramanujan partition microstates count करते हैं\n"
    "   → Steepest descent → Vacuum Energy finite!\n"
    "   → Ramanujan-Bose Constant B_RB(z) emerge करता है\n\n"
    "📌 Paper 3 (Proof):\n"
    "   Paper 1 + Paper 2 = Grand Unified Action\n"
    "   → Ω_Λ = 0.684 (Planck 2018 से match!)\n"
    "   → MCMC से Cosmic Chronometer data fit\n\n"
    "📌 Paper 4 (Main Result):\n"
    "   Hubble Tension = Universe का dynamical state change\n"
    "   → 62.4% Jeans scale + 9.3% Interval + 1.7% BRB + 1.0% LSS\n"
    "   → S₈ tension भी simultaneously resolve\n"
    "   → MCMC: 1679 data points से validation",
    title="RBIC का सम्पूर्ण Architecture"
)

add_para(
    "RBIC का सबसे बड़ा intellectual contribution यह है कि इसने तीन अलग-अलग "
    "mathematical traditions को एक framework में जोड़ा:", indent=True
)
add_bullet("रामानुजन की Number Theory (भारतीय गणित)")
add_bullet("Sur Sir की Modified Measure Theory (ज्यामितीय भौतिकी)")
add_bullet("Bose-Einstein Condensation (क्वांटम सांख्यिकीय भौतिकी)")

add_para(
    "यह एक ऐसी theory है जो कहती है: ब्रह्माण्ड एक living, breathing quantum object है "
    "जिसकी Dark Energy static नहीं है — वह evolve करती है, activate होती है, और "
    "अपने आप को Ramanujan के mathematical laws के अनुसार regulate करती है।", indent=True
)
add_para(
    "बिना किसी formal scientific institution के, केवल गहरी जिज्ञासा और अथक परिश्रम से "
    "यह framework बनाया गया। यह साबित करता है कि science किसी institute की property नहीं — "
    "यह उस हर व्यक्ति की है जो सच्चाई की तलाश करता है।", indent=True
)

add_separator()
add_title("— समाप्त —", size=16, color=(120,120,120), bold=False, space_before=20)

# ── SAVE ──────────────────────────────────────────────────────────────────────
output_path = r"D:\research\RBIC_Book\RBIC_Theory_Book_Master.docx"
doc.save(output_path)
print(f"Book saved: {output_path}")
