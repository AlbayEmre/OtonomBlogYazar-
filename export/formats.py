"""
Export to Multiple Formats
"""
import os
import markdown2
from docx import Document

# Optional PDF support
try:
    from weasyprint import HTML
    PDF_AVAILABLE = True
except (ImportError, OSError):
    PDF_AVAILABLE = False
    HTML = None
from docx.shared import Inches, Pt
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT


def export_html(md_content, output_path, topic="Blog"):
    """Export markdown to HTML"""
    html_content = markdown2.markdown(
        md_content,
        extras=["fenced-code-blocks", "tables", "header-ids"]
    )
    
    template = f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{topic}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            line-height: 1.6;
            color: #333;
        }}
        h1, h2, h3 {{
            color: #2c3e50;
            margin-top: 1.5em;
        }}
        code {{
            background: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Consolas', monospace;
        }}
        pre {{
            background: #f4f4f4;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }}
        pre code {{
            background: none;
            padding: 0;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 1em 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }}
        th {{
            background-color: #f2f2f2;
        }}
        blockquote {{
            border-left: 4px solid #ddd;
            padding-left: 20px;
            margin-left: 0;
            color: #666;
        }}
    </style>
</head>
<body>
{html_content}
</body>
</html>"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(template)
    
    return output_path


def export_pdf(html_path, pdf_path):
    """Export HTML to PDF"""
    if not PDF_AVAILABLE:
        print("⚠️  PDF export not available (WeasyPrint requires GTK libraries on Windows)")
        return None
    
    try:
        HTML(html_path).write_pdf(pdf_path)
        return pdf_path
    except Exception as e:
        print(f"PDF export error: {e}")
        return None


def export_docx(md_content, output_path, topic="Blog"):
    """Export markdown to professionally formatted DOCX"""
    from docx.shared import RGBColor, Inches, Pt
    from docx.enum.text import WD_PARAGRAPH_ALIGNMENT, WD_LINE_SPACING
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    
    doc = Document()
    
    # Set document margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
    
    # Add professional title with color
    title = doc.add_heading(topic, 0)
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    title_run = title.runs[0]
    title_run.font.size = Pt(24)
    title_run.font.color.rgb = RGBColor(0, 51, 102)  # Dark blue
    title_run.bold = True
    
    # Add separator line
    doc.add_paragraph('_' * 80)
    
    # Add spacing
    doc.add_paragraph()
    
    # Parse markdown with better formatting
    lines = md_content.split('\n')
    in_code_block = False
    code_language = None
    code_lines = []
    
    for line in lines:
        line_stripped = line.strip()
        
        if not line_stripped:
            doc.add_paragraph()
            continue
        
        # Code blocks
        if line_stripped.startswith('```'):
            if not in_code_block:
                # Starting code block
                in_code_block = True
                code_language = line_stripped[3:].strip()
                code_lines = []
            else:
                # Ending code block
                in_code_block = False
                # Add code block with styling
                code_para = doc.add_paragraph()
                code_para.paragraph_format.left_indent = Inches(0.5)
                code_para.paragraph_format.space_before = Pt(6)
                code_para.paragraph_format.space_after = Pt(6)
                
                # Add language label if present
                if code_language:
                    lang_run = code_para.add_run(f"[{code_language}]\n")
                    lang_run.font.size = Pt(9)
                    lang_run.font.color.rgb = RGBColor(128, 128, 128)
                    lang_run.italic = True
                
                # Add code content
                code_run = code_para.add_run('\n'.join(code_lines))
                code_run.font.name = 'Consolas'
                code_run.font.size = Pt(9)
                code_run.font.color.rgb = RGBColor(0, 0, 0)
                
                # Add background color (light gray)
                shading_elm = OxmlElement('w:shd')
                shading_elm.set(qn('w:fill'), 'F5F5F5')
                code_para._element.get_or_add_pPr().append(shading_elm)
                
                code_language = None
                code_lines = []
            continue
        
        if in_code_block:
            code_lines.append(line)
            continue
        
        # H1 Headers
        if line_stripped.startswith('# '):
            heading = doc.add_heading(line_stripped[2:], level=1)
            heading_run = heading.runs[0]
            heading_run.font.size = Pt(18)
            heading_run.font.color.rgb = RGBColor(0, 102, 204)  # Blue
            heading_run.bold = True
            
        # H2 Headers
        elif line_stripped.startswith('## '):
            heading = doc.add_heading(line_stripped[3:], level=2)
            heading_run = heading.runs[0]
            heading_run.font.size = Pt(14)
            heading_run.font.color.rgb = RGBColor(51, 153, 102)  # Green
            heading_run.bold = True
            
        # H3 Headers
        elif line_stripped.startswith('### '):
            heading = doc.add_heading(line_stripped[4:], level=3)
            heading_run = heading.runs[0]
            heading_run.font.size = Pt(12)
            heading_run.font.color.rgb = RGBColor(102, 102, 102)  # Gray
            heading_run.bold = True
            
        # Bullet lists
        elif line_stripped.startswith('- ') or line_stripped.startswith('* '):
            para = doc.add_paragraph(line_stripped[2:], style='List Bullet')
            para.paragraph_format.left_indent = Inches(0.25)
            para.paragraph_format.space_after = Pt(3)
            
        # Numbered lists
        elif line_stripped.startswith(('1. ', '2. ', '3. ', '4. ', '5. ', '6. ', '7. ', '8. ', '9. ')):
            para = doc.add_paragraph(line_stripped[3:], style='List Number')
            para.paragraph_format.left_indent = Inches(0.25)
            para.paragraph_format.space_after = Pt(3)
            
        # Blockquotes
        elif line_stripped.startswith('>'):
            para = doc.add_paragraph(line_stripped[1:].strip())
            para.paragraph_format.left_indent = Inches(0.5)
            para_run = para.runs[0]
            para_run.font.italic = True
            para_run.font.color.rgb = RGBColor(96, 96, 96)
            
            # Add left border (quote style)
            pPr = para._element.get_or_add_pPr()
            borders = OxmlElement('w:pBdr')
            left = OxmlElement('w:left')
            left.set(qn('w:val'), 'single')
            left.set(qn('w:sz'), '12')
            left.set(qn('w:space'), '4')
            left.set(qn('w:color'), '0066CC')
            borders.append(left)
            pPr.append(borders)
            
        # Bold text (simple detection)
        elif '**' in line_stripped:
            para = doc.add_paragraph()
            para.paragraph_format.space_after = Pt(6)
            para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            
            parts = line_stripped.split('**')
            for i, part in enumerate(parts):
                run = para.add_run(part)
                run.font.size = Pt(11)
                if i % 2 == 1:  # Odd indices are bold
                    run.bold = True
                    run.font.color.rgb = RGBColor(0, 0, 0)
                    
        # Inline code
        elif '`' in line_stripped:
            para = doc.add_paragraph()
            para.paragraph_format.space_after = Pt(6)
            
            parts = line_stripped.split('`')
            for i, part in enumerate(parts):
                run = para.add_run(part)
                run.font.size = Pt(11)
                if i % 2 == 1:  # Odd indices are code
                    run.font.name = 'Consolas'
                    run.font.size = Pt(10)
                    run.font.color.rgb = RGBColor(220, 20, 60)  # Crimson
                    
        # Regular paragraph
        else:
            para = doc.add_paragraph(line_stripped)
            para.paragraph_format.space_after = Pt(6)
            para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            para_run = para.runs[0] if para.runs else None
            if para_run:
                para_run.font.size = Pt(11)
                para_run.font.color.rgb = RGBColor(0, 0, 0)
    
    # Add footer with metadata
    section = doc.sections[0]
    footer = section.footer
    footer_para = footer.paragraphs[0]
    footer_para.text = f"Oluşturulma Tarihi: {__import__('datetime').datetime.now().strftime('%d.%m.%Y %H:%M')} | Otonom Blog Yazarı"
    footer_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    footer_run = footer_para.runs[0]
    footer_run.font.size = Pt(8)
    footer_run.font.color.rgb = RGBColor(128, 128, 128)
    
    doc.save(output_path)
    return output_path


def export_all(md_content, base_path, topic, formats):
    """Export to all requested formats"""
    results = {}
    
    # Always save MD
    md_path = f"{base_path}.md"
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(md_content)
    results['md'] = md_path
    
    # HTML
    if 'html' in formats:
        html_path = f"{base_path}.html"
        results['html'] = export_html(md_content, html_path, topic)
    
    # PDF (requires HTML first)
    if 'pdf' in formats:
        if 'html' not in results:
            html_path = f"{base_path}_temp.html"
            export_html(md_content, html_path, topic)
        else:
            html_path = results['html']
        
        pdf_path = f"{base_path}.pdf"
        pdf_result = export_pdf(html_path, pdf_path)
        if pdf_result:
            results['pdf'] = pdf_result
        
        # Clean up temp HTML
        if 'html' not in formats and os.path.exists(f"{base_path}_temp.html"):
            os.remove(f"{base_path}_temp.html")
    
    # DOCX
    if 'docx' in formats:
        docx_path = f"{base_path}.docx"
        results['docx'] = export_docx(md_content, docx_path, topic)
    
    return results
