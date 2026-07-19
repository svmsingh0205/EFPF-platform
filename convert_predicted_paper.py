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
print("Reading UPTET_2026_PREDICTED_PAPER.md...")
with open('UPTET_2026_PREDICTED_PAPER.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Split by lines
lines = content.split('\n')

print(f"Processing {len(lines)} lines...")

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
        run.font.size = Pt(16)
    
    # Sub-heading (## )
    elif line.startswith('## ') and not line.startswith('### '):
        heading = doc.add_heading(line[3:], level=2)
        run = heading.runs[0]
        run.font.color.rgb = RGBColor(0, 102, 204)
        run.font.size = Pt(14)
    
    # Sub-sub-heading (### )
    elif line.startswith('### '):
        heading = doc.add_heading(line[4:], level=3)
        run = heading.runs[0]
        run.font.size = Pt(12)
    
    # Table rows (skip headers with ---)
    elif line.startswith('|') and '---' not in line:
        doc.add_paragraph(line)
    
    # Horizontal rule
    elif line == '---':
        doc.add_paragraph('═' * 80)
    
    # Bold text with special markers
    elif line.startswith('**प्रश्न') and '**' in line[5:]:
        p = doc.add_paragraph()
        run = p.add_run(line[2:line.find('**', 2)])
        run.bold = True
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0, 0, 128)
        # Add rest of the line
        if len(line) > line.find('**', 2) + 2:
            p.add_run(line[line.find('**', 2) + 2:])
    
    elif line.startswith('**Question') and '**' in line[5:]:
        p = doc.add_paragraph()
        run = p.add_run(line[2:line.find('**', 2)])
        run.bold = True
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0, 0, 128)
        # Add rest of the line
        if len(line) > line.find('**', 2) + 2:
            p.add_run(line[line.find('**', 2) + 2:])
    
    # Answer options
    elif line.startswith('A. ') or line.startswith('B. ') or line.startswith('C. ') or line.startswith('D. '):
        p = doc.add_paragraph(line, style='List Bullet')
        p.paragraph_format.left_indent = Inches(0.5)
    
    # Special formatting for checkmarks and bullets
    elif line.startswith('✓ ') or line.startswith('✅ ') or line.startswith('🎯 '):
        p = doc.add_paragraph(line)
        p.paragraph_format.left_indent = Inches(0.3)
    
    # Bold standalone markers
    elif line.startswith('**') and line.endswith('**') and len(line) < 100:
        p = doc.add_paragraph()
        run = p.add_run(line[2:-2])
        run.bold = True
        run.font.size = Pt(11)
    
    # Regular paragraph
    else:
        doc.add_paragraph(line)

# Save the document
output_file = 'UPTET_2026_PREDICTED_PAPER.docx'
doc.save(output_file)
print(f"\n✓ DOCX file created successfully!")
print(f"Location: {output_file}")
print(f"Total lines processed: {len(lines)}")
