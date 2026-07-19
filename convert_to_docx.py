from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Create a new Document
doc = Document()

# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Mangal'
font.size = Pt(11)

# Read the markdown file
with open('UPTET_2026_Practice_Question_Bank.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Split by lines
lines = content.split('\n')

for line in lines:
    line = line.strip()
    
    if not line:
        continue
    
    # Main heading (# )
    if line.startswith('# ') and not line.startswith('## '):
        heading = doc.add_heading(line[2:], level=1)
        heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = heading.runs[0]
        run.font.color.rgb = RGBColor(0, 51, 102)
    
    # Sub-heading (## )
    elif line.startswith('## ') and not line.startswith('### '):
        heading = doc.add_heading(line[3:], level=2)
        run = heading.runs[0]
        run.font.color.rgb = RGBColor(0, 102, 204)
    
    # Table separator
    elif line.startswith('|') and '---' not in line:
        # Skip table lines for now (simple approach)
        doc.add_paragraph(line)
    
    # Horizontal rule
    elif line == '---':
        doc.add_paragraph('_' * 80)
    
    # Bold text (starts with **)
    elif line.startswith('**') and line.endswith('**'):
        p = doc.add_paragraph()
        run = p.add_run(line[2:-2])
        run.bold = True
        run.font.size = Pt(11)
    
    # Numbered list or questions
    elif line.startswith('A. ') or line.startswith('B. ') or line.startswith('C. ') or line.startswith('D. '):
        p = doc.add_paragraph(line, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.5)
    
    # Regular paragraph
    else:
        doc.add_paragraph(line)

# Save the document
doc.save('UPTET_2026_Practice_Question_Bank.docx')
print("✓ DOCX file created successfully!")
print("Location: UPTET_2026_Practice_Question_Bank.docx")
