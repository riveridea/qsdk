#!/usr/bin/env python3
"""
Convert markdown summary to PDF using ReportLab
"""

import re
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

def read_markdown(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def markdown_to_pdf(md_content, output_pdf):
    # Create PDF document
    doc = SimpleDocTemplate(
        output_pdf,
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=1*inch,
        bottomMargin=0.75*inch,
    )

    # Container for PDF elements
    story = []

    # Define styles
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=HexColor('#1a1a1a'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )

    h1_style = ParagraphStyle(
        'CustomH1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=HexColor('#2c5aa0'),
        spaceAfter=12,
        spaceBefore=16,
        fontName='Helvetica-Bold'
    )

    h2_style = ParagraphStyle(
        'CustomH2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=HexColor('#2c5aa0'),
        spaceAfter=10,
        spaceBefore=14,
        fontName='Helvetica-Bold'
    )

    h3_style = ParagraphStyle(
        'CustomH3',
        parent=styles['Heading3'],
        fontSize=12,
        textColor=HexColor('#333333'),
        spaceAfter=8,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )

    h4_style = ParagraphStyle(
        'CustomH4',
        parent=styles['Heading4'],
        fontSize=11,
        textColor=HexColor('#444444'),
        spaceAfter=6,
        spaceBefore=8,
        fontName='Helvetica-Bold'
    )

    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=10,
        spaceAfter=6,
        alignment=TA_LEFT,
    )

    code_style = ParagraphStyle(
        'CustomCode',
        parent=styles['Code'],
        fontSize=9,
        textColor=HexColor('#d73a49'),
        fontName='Courier',
        leftIndent=20,
        spaceAfter=6,
    )

    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['BodyText'],
        fontSize=10,
        leftIndent=20,
        spaceAfter=4,
    )

    # Process markdown line by line
    lines = md_content.split('\n')
    i = 0
    in_code_block = False
    in_table = False
    table_data = []

    while i < len(lines):
        line = lines[i]

        # Handle code blocks
        if line.strip().startswith('```'):
            in_code_block = not in_code_block
            i += 1
            continue

        if in_code_block:
            text = line.replace('<', '&lt;').replace('>', '&gt;')
            story.append(Paragraph(f'<font name="Courier" size="9">{text}</font>', code_style))
            i += 1
            continue

        # Handle horizontal rules
        if line.strip() == '---':
            story.append(Spacer(1, 0.2*inch))
            i += 1
            continue

        # Handle tables
        if '|' in line and line.strip().startswith('|'):
            if not in_table:
                in_table = True
                table_data = []

            # Parse table row
            cells = [cell.strip() for cell in line.split('|')[1:-1]]

            # Skip separator rows (|---|---|)
            if all(re.match(r'^-+$', cell.strip()) for cell in cells if cell.strip()):
                i += 1
                continue

            table_data.append(cells)
            i += 1

            # Check if next line is still part of table
            if i < len(lines) and ('|' not in lines[i] or not lines[i].strip().startswith('|')):
                # End of table, create it
                if table_data:
                    t = Table(table_data)
                    t.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#2c5aa0')),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, 0), 10),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                        ('GRID', (0, 0), (-1, -1), 1, HexColor('#cccccc'))
                    ]))
                    story.append(t)
                    story.append(Spacer(1, 0.2*inch))
                in_table = False
            continue

        # Handle headings
        if line.startswith('# '):
            text = line[2:].strip()
            # Remove markdown bold markers
            text = text.replace('**', '')
            story.append(Paragraph(text, title_style))
            i += 1
            continue
        elif line.startswith('## '):
            text = line[3:].strip()
            text = text.replace('**', '')
            story.append(Paragraph(text, h1_style))
            i += 1
            continue
        elif line.startswith('### '):
            text = line[4:].strip()
            text = text.replace('**', '')
            story.append(Paragraph(text, h2_style))
            i += 1
            continue
        elif line.startswith('#### '):
            text = line[5:].strip()
            text = text.replace('**', '')
            story.append(Paragraph(text, h3_style))
            i += 1
            continue

        # Handle bullet points
        if line.strip().startswith('- '):
            text = line.strip()[2:]
            # Process inline markdown
            text = process_inline_markdown(text)
            story.append(Paragraph(f'• {text}', bullet_style))
            i += 1
            continue

        # Handle regular text
        if line.strip():
            text = process_inline_markdown(line.strip())
            story.append(Paragraph(text, body_style))
        else:
            story.append(Spacer(1, 0.1*inch))

        i += 1

    # Build PDF
    doc.build(story)
    print(f"PDF generated successfully: {output_pdf}")

def process_inline_markdown(text):
    """Process inline markdown formatting"""
    # Escape special characters for ReportLab
    text = text.replace('&', '&amp;')
    text = text.replace('<', '&lt;')
    text = text.replace('>', '&gt;')

    # Bold text
    text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)

    # Inline code
    text = re.sub(r'`(.+?)`', r'<font name="Courier" color="#d73a49">\1</font>', text)

    return text

if __name__ == '__main__':
    input_md = '/home/user/qsdk/QSDK_vs_OpenWRT_Summary.md'
    output_pdf = '/home/user/qsdk/QSDK_vs_OpenWRT_Summary.pdf'

    print("Reading markdown file...")
    md_content = read_markdown(input_md)

    print("Converting to PDF...")
    markdown_to_pdf(md_content, output_pdf)

    print("Done!")
