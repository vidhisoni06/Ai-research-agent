import io
import re
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


def format_line(text):
    """Make text safe for ReportLab, then add bold text and links."""
    text = escape(text)  # handles <, > and &
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r'(https?://[^\s<"]+)',
                  r'<link href="\1" color="blue">\1</link>', text)


def add_page_number(canvas, document):
    canvas.setFont("Helvetica", 9)
    canvas.drawCentredString(A4[0] / 2, 30, f"Page {document.page}")


def make_pdf(report):
    """Convert the report text into PDF bytes."""
    buffer = io.BytesIO()  # a file held in memory
    document = SimpleDocTemplate(buffer, pagesize=A4, title="Research Report")
    styles = getSampleStyleSheet()
    story = []  # everything that goes on the pages

    for line in report.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("## "):
            story.append(Paragraph(format_line(line[3:]), styles["Heading2"]))
        elif line.startswith("# "):
            story.append(Paragraph(format_line(line[2:]), styles["Title"]))
        elif line.startswith("- "):
            story.append(Paragraph(format_line(line[2:]), styles["BodyText"],
                                   bulletText="•"))
        else:
            story.append(Paragraph(format_line(line), styles["BodyText"]))
        story.append(Spacer(1, 4))  # small gap

    document.build(story, onFirstPage=add_page_number,
                   onLaterPages=add_page_number)
    return buffer.getvalue()


if __name__ == "__main__":
    sample = ("# Test Report\n\n## Findings\n\n- **Speed**: A & B [S1]\n\n"
              "## References\n\n- [S1] Sample. https://example.com")
    with open("test_report.pdf", "wb") as file:
        file.write(make_pdf(sample))
    print("Created test_report.pdf")