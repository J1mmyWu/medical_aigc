from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.platypus import Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(text, output_path="outputs/report.pdf"):

    doc = SimpleDocTemplate(output_path)
    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("Clinical Research Analysis Report", styles['Title']))
    story.append(Spacer(1, 20))
    story.append(Paragraph(text, styles['BodyText']))

    doc.build(story)

    return output_path