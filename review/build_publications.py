"""Regenerate the private PDF and PowerPoint from the review source and R2 CAD images."""
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

here = Path(__file__).resolve().parent
styles = getSampleStyleSheet()
story = []
for line in (here / 'whitepaper.md').read_text().splitlines():
    if line:
        style = 'Title' if line.startswith('# ') else 'Heading2' if line.startswith('## ') else 'BodyText'
        story.extend([Paragraph(escape(line.lstrip('# ')), styles[style]), Spacer(1, 5)])
SimpleDocTemplate(str(here / 'AURA-whitepaper.pdf'), title='Project AURA engineering review').build(story)

slides = [
    ('Project AURA', 'A mobile light and camera for personal computing. Resol seeks a laboratory partner for a stationary integration mock-up and guarded propulsion study.', 'assembled'),
    ('The first interaction', 'At a workbench, the user chooses a frame, asks a question and hears a response. A nearby station runs the model. The camera and light supply the mobile point of view.', 'exploded'),
    ('Three independent systems', 'Aircraft: Pixhawk stabilization, pilot override, camera and light.\nStation: voice, image understanding and local tasks.\nPad: marker landing study and removable-pack service.', None),
    ('Mass changes the flight case', '1.033 kg allocated with reserve\n209 W modeled hover at 48% lumped efficiency\n7.49 minutes estimated from 80% usable pack energy\nGuarded thrust target: 517 gf per motor. All values require measurement.', None),
    ('What reviewers can reproduce', 'Four original R2 fit-check meshes and dimensioned drawings.\n47 passing software tests, including a local HTTP request and consent withdrawal in a planar simulation.\nEditable passive pad, electrical topology and mass model.', None),
    ('What could stop the project', 'A guard may consume too much thrust or clearance. Four horizontal sensors leave diagonal blind sectors. Pack sag and enclosure heat can shorten usable runtime. Each risk needs an instrumented result.', None),
    ('Collaboration request', 'Robotics lab: measure guarded thrust, noise and containment.\nElectrical team: characterize rail and thermal margins.\nInteraction team: evaluate stationary voice, vision and privacy.\nDecision: proceed to controlled flight development only after independent review.', None),
]
deck = Presentation()
deck.slide_width, deck.slide_height = Inches(13.333), Inches(7.5)
for title, body, figure in slides:
    slide = deck.slides.add_slide(deck.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = RGBColor.from_string('142734')
    for message, y, size, width, color in [(title,.65,38,12,'A4E0D9'),(body,2,23,5.9 if figure else 11.7,'FAF6EC')]:
        frame = slide.shapes.add_textbox(Inches(.7), Inches(y), Inches(width), Inches(4.95)).text_frame
        frame.word_wrap = True
        for i, line in enumerate(message.splitlines()):
            p = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
            p.text = line
            p.font.size = Pt(size)
            p.font.color.rgb = RGBColor.from_string(color)
            p.space_after = Pt(14)
    if figure:
        slide.shapes.add_picture(str(here.parent / 'r2/cad' / (figure+'.png')), Inches(6.9), Inches(1.85), width=Inches(5.7))
deck.save(here / 'AURA-collaboration.pptx')
