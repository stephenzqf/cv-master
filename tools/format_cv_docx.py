import sys

import docx
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

path = sys.argv[1] if len(sys.argv) > 1 else r"CV\current\Qingfeng_Zhang_CV.docx"
d = docx.Document(path)
s = d.sections[0]
s.page_width = Cm(21.0)
s.page_height = Cm(29.7)
s.top_margin = Cm(1.5)
s.bottom_margin = Cm(1.4)
s.left_margin = Cm(1.8)
s.right_margin = Cm(1.8)
s.header_distance = Cm(0.8)
s.footer_distance = Cm(0.7)

for name in ("Normal", "First Paragraph", "Body Text", "Compact"):
    try:
        st = d.styles[name]
    except KeyError:
        continue
    st.font.name = "Times New Roman"
    st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    pf = st.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.line_spacing = 1.08

h = d.styles["Heading 1"]
h.font.name = "Times New Roman"
h.font.size = Pt(13)
h.font.bold = True
h.font.color.rgb = RGBColor(25, 59, 103)
h.paragraph_format.space_before = Pt(8)
h.paragraph_format.space_after = Pt(3)
h.paragraph_format.line_spacing = 1.0
h.paragraph_format.keep_with_next = True

for para in d.paragraphs:
    pf = para.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    if para.style.name != "Heading 1":
        pf.line_spacing = 1.08

for r in d.paragraphs[0].runs:
    if r.text.strip() == "Qingfeng Zhang":
        r.font.size = Pt(27)

s.different_first_page_header_footer = True


def add_field(par, instr, placeholder):
    runs = []
    r1 = par.add_run()
    f1 = OxmlElement("w:fldChar")
    f1.set(qn("w:fldCharType"), "begin")
    r1._r.append(f1)
    runs.append(r1)

    r2 = par.add_run()
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    r2._r.append(it)
    runs.append(r2)

    r3 = par.add_run()
    f2 = OxmlElement("w:fldChar")
    f2.set(qn("w:fldCharType"), "separate")
    r3._r.append(f2)
    runs.append(r3)

    r4 = par.add_run(placeholder)
    runs.append(r4)

    r5 = par.add_run()
    f3 = OxmlElement("w:fldChar")
    f3.set(qn("w:fldCharType"), "end")
    r5._r.append(f3)
    runs.append(r5)

    for r in runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(90, 96, 106)


fp = s.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
add_field(fp, " PAGE ", "1")
sep = fp.add_run(" / ")
sep.font.name = "Times New Roman"
sep.font.size = Pt(8.5)
sep.font.color.rgb = RGBColor(90, 96, 106)
add_field(fp, " NUMPAGES ", "2")

hp = s.header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = hp.add_run("Qingfeng Zhang \u00b7 Curriculum Vitae")
r.font.name = "Times New Roman"
r.font.size = Pt(8.5)
r.font.color.rgb = RGBColor(90, 96, 106)

d.save(path)
print("saved")
