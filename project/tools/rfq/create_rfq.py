"""Build the preliminary supplier RFQ. Requires reportlab, Pillow and pypdf.

Example: python project/tools/rfq/create_rfq.py --image PATH --drawings PATH --output-dir PATH
"""
import argparse
from io import BytesIO
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image,
                                PageBreak, KeepTogether)
from pypdf import PdfReader, PdfWriter

HERE = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--image', required=True, type=Path)
    parser.add_argument('--drawings', required=True, type=Path, help='Preliminary reference drawing PDF to append')
    parser.add_argument('--output-dir', required=True, type=Path)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    text = (HERE / 'detailed_requirements.txt').read_text(encoding='utf-8')
    (args.output_dir / 'Alibaba_Detailed_Requirements.txt').write_text(text, encoding='utf-8')
    pdf = args.output_dir / 'Latoun_Preliminary_RFQ.pdf'
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='TitleCustom', fontName='Helvetica-Bold', fontSize=22, leading=26, textColor=colors.HexColor('#30291f'), spaceAfter=7))
    styles.add(ParagraphStyle(name='Kicker', fontName='Helvetica-Bold', fontSize=9, leading=12, textColor=colors.HexColor('#98733c'), spaceAfter=10))
    styles.add(ParagraphStyle(name='SectionCustom', fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=colors.HexColor('#846334'), spaceBefore=10, spaceAfter=4))
    styles.add(ParagraphStyle(name='BodyCustom', fontName='Helvetica', fontSize=9.5, leading=14, textColor=colors.HexColor('#292929'), spaceAfter=6))
    styles.add(ParagraphStyle(name='CaptionCustom', parent=styles['BodyCustom'], fontSize=8, leading=11, alignment=TA_CENTER, textColor=colors.HexColor('#777069')))
    def p(s): return Paragraph(escape(s), styles['BodyCustom'])
    def h(s): return Paragraph(escape(s), styles['SectionCustom'])
    story = [Paragraph('LATOUN  /  SUPPLIER INQUIRY', styles['Kicker']),
             Paragraph('Premium metal wall devices', styles['TitleCustom']),
             p('Preliminary OEM / ODM request for quotation  |  United States market'),
             Image(str(args.image), width=7.05*inch, height=2.73*inch, kind='proportional'),
             Paragraph('Concept rendering: dimmer, outlet and toggle switch. Appearance is illustrative.', styles['CaptionCustom']),
             h('The opportunity'),
             p('Latoun is developing a coordinated family of architectural wall devices. We seek a manufacturing partner to integrate existing US-listed or certified electrical cores with custom, substantial real-metal plates and visible controls.'),
             h('Initial product direction'),
             p('Toggle-style switch, rotary push-on/off dimmer and duplex outlet, with one- and two-gang plates. Solid brass and stainless steel are candidate materials; brushed and polished finishes are of interest. Designs, material thickness and interfaces remain open to engineering review.'),
             h('Electrical and integration'),
             p('Intended for standard US wall boxes and 120 V / 60 Hz. Propose existing cores and their manufacturer, model, datasheets and US listing/certification. Explain mounting, clearances, insulation and grounding for the metal parts, and whether integration requires altering the core.'),
             PageBreak(), Paragraph('SUPPLIER RESPONSE', styles['Kicker']),
             Paragraph('What we would like to learn', styles['TitleCustom']),
             h('LED dimmer'),
             p('Propose a rotary dimmer core for dimmable LED lamps. We are interested in trailing-edge (reverse-phase / ELV) where appropriate; alternatives are welcome. Identify the dimming method, LED load range, neutral requirement, push-on/off operation and lamp compatibility limitations.'),
             h('Manufacturing and certification'),
             p('Describe relevant OEM experience, similar work, proposed metal processes, finishes, DFM, assembly and quality controls. Explain a practical route to applicable US finished-product safety certification, including expected testing, cost and timing. A certified core alone does not establish certification of the final assembly.'),
             h('Proposed manufacturing steps'),
             p('Review design and core interfaces for DFM; produce prototype plates, inserts and controls; deburr and finish visible metal; make and fit mounting and insulating parts; assemble cores and grounding hardware; inspect fit and finish; and perform appropriate mechanical and electrical safety checks. Please recommend your process and identify in-house and subcontracted steps.'),
             h('Pricing and timing'),
             p('Please quote 3-5 engineering samples, a 50-unit pilot, and production quantities of 100, 500, 1,000 and 5,000 units per product / configuration. Provide tooling / engineering costs, lead times and MOQ. Identify currency, price basis and assumptions; separate tooling, packaging, shipping and certification costs or exclusions.'),
             h('Next steps'),
             p('Share company information, relevant examples, candidate core datasheets and certification details, plus options for branding and packaging. The product mix and quantities are not yet committed. SOLIDWORKS 2026 files or STEP files are available for further engineering discussion with selected suppliers under a confidentiality agreement.'),
             Spacer(1, 8),
             p('Design status: early concept. The following reference drawings are scene-derived and are not released production drawings; mechanisms, tolerances, interfaces and compliance remain to be resolved jointly.')]
    def footer(canvas, doc):
        canvas.setStrokeColor(colors.HexColor('#d8cbb7'))
        canvas.line(0.72*inch, 0.55*inch, 7.78*inch, 0.55*inch)
        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(colors.HexColor('#71685a'))
        canvas.drawString(0.72*inch, 0.36*inch, 'LATOUN  |  PRELIMINARY RFQ')
        canvas.drawRightString(7.78*inch, 0.36*inch, str(doc.page))
    cover = BytesIO()
    SimpleDocTemplate(cover, pagesize=(8.5*inch, 11*inch), leftMargin=.72*inch, rightMargin=.72*inch, topMargin=.6*inch, bottomMargin=.72*inch, title='Latoun Preliminary Supplier RFQ', author='Latoun').build(story, onFirstPage=footer, onLaterPages=footer)
    cover.seek(0)
    writer = PdfWriter()
    writer.append(PdfReader(cover))
    writer.append(PdfReader(str(args.drawings)))
    writer.add_metadata({'/Title': 'Latoun Preliminary Supplier RFQ', '/Author': 'Latoun'})
    with pdf.open('wb') as output:
        writer.write(output)
    print(pdf)

if __name__ == '__main__':
    main()
