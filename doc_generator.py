import io
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from typing import Dict, Any

def add_header(doc: Document, text: str):
    """Add a bold, uppercase section header."""
    p = doc.add_paragraph()
    run = p.add_run(text.upper())
    run.bold = True
    run.font.size = Pt(11)
    run.font.name = 'Calibri'
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    
    # Add a thin bottom border to the paragraph (requires XML manipulation or simply appending a border-like line, but a simple header is often enough. For this case, we avoid complex XML unless requested.)

def create_tailored_docx(resume_data: Dict[str, Any]) -> io.BytesIO:
    """
    Takes the structured JSON from Gemini and generates a nicely formatted Word document
    that mimics the style seen in the provided screenshot.
    """
    doc = Document()

    # Set margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.5)
        section.right_margin = Inches(0.5)

    # 1. Personal Info Header (Centered)
    personal = resume_data.get("personal_info", {})
    
    name_p = doc.add_paragraph()
    name_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    name_run = name_p.add_run(personal.get("name", "Name").upper())
    name_run.bold = True
    name_run.font.size = Pt(14)
    name_run.font.name = 'Calibri'

    contact_p = doc.add_paragraph()
    contact_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    contact_parts = []
    if personal.get("address"): contact_parts.append(personal.get("address"))
    if personal.get("email"): contact_parts.append(personal.get("email"))
    if personal.get("phone"): contact_parts.append(personal.get("phone"))
    if personal.get("linkedin"): contact_parts.append(personal.get("linkedin"))
    if personal.get("github"): contact_parts.append(personal.get("github"))
    
    contact_run = contact_p.add_run(" | ".join(contact_parts))
    contact_run.font.size = Pt(10)
    contact_run.font.name = 'Calibri'
    contact_p.paragraph_format.space_after = Pt(12)

    # 2. Education
    education = resume_data.get("education", [])
    if education:
        add_header(doc, "EDUCATION")
        for edu in education:
            # We want School | Location aligned left, Date aligned right.
            # A simple way in python-docx is a two-column table or tabs. We'll use tabs.
            p = doc.add_paragraph()
            p.paragraph_format.tab_stops.add_tab_stop(Inches(7.5), WD_TAB_ALIGNMENT.RIGHT)
            
            school_run = p.add_run(f"{edu.get('school', '')} ")
            school_run.bold = True
            
            location_run = p.add_run(f"| {edu.get('location', '')} ")
            
            degree_str = f"| {edu.get('degree', '')}"
            if edu.get("gpa"):
                degree_str += f" | GPA: {edu.get('gpa')}"
            
            p.add_run(degree_str + f"\t{edu.get('date', '')}")
            # For simplicity, we put degree on the same line or next line depending on data. Let's put degree on next line if large, otherwise same line.
            p.paragraph_format.space_after = Pt(2)
            
            # Sub-line for degree if requested, though screenshot shows Degree on the left, Date on the right.
            
    # 3. Relevant Coursework
    coursework = resume_data.get("relevant_coursework", "")
    if coursework:
        add_header(doc, "RELEVANT COURSEWORK")
        p = doc.add_paragraph(coursework)
        p.style.font.name = 'Calibri'
        p.style.font.size = Pt(10)
        p.paragraph_format.space_after = Pt(6)

    # 4. Technical Skills
    skills = resume_data.get("technical_skills", {})
    if skills:
        add_header(doc, "TECHNICAL SKILLS")
        for category, items in skills.items():
            if items:
                p = doc.add_paragraph()
                p.paragraph_format.space_after = Pt(0)
                cat_run = p.add_run(f"{category}: ")
                cat_run.bold = True
                cat_run.font.size = Pt(10)
                cat_run.font.name = 'Calibri'
                
                if isinstance(items, list):
                    items_str = " | ".join(items)
                else:
                    items_str = str(items).replace(",", " |")
                items_run = p.add_run(items_str)
                items_run.font.size = Pt(10)
                items_run.font.name = 'Calibri'

    # 5. Projects
    projects = resume_data.get("projects", [])
    if projects:
        add_header(doc, "PROJECTS & HACKATHONS")
        for proj in projects:
            p = doc.add_paragraph()
            p.paragraph_format.tab_stops.add_tab_stop(Inches(7.5), WD_TAB_ALIGNMENT.RIGHT)
            p.paragraph_format.space_after = Pt(2)
            
            name_run = p.add_run(proj.get("name", ""))
            name_run.bold = True
            
            p.add_run(f"\t{proj.get('date', '')}")
            
            for bullet in proj.get("bullets", []):
                bp = doc.add_paragraph(bullet, style='List Bullet')
                bp.paragraph_format.space_after = Pt(2)
                bp.style.font.name = 'Calibri'
                bp.style.font.size = Pt(10)

    # 6. Experience
    experience = resume_data.get("experience", [])
    if experience:
        add_header(doc, "PROFESSIONAL EXPERIENCE")
        for exp in experience:
            p = doc.add_paragraph()
            p.paragraph_format.tab_stops.add_tab_stop(Inches(7.5), WD_TAB_ALIGNMENT.RIGHT)
            p.paragraph_format.space_after = Pt(2)
            
            comp_run = p.add_run(exp.get("company", ""))
            comp_run.bold = True
            
            p.add_run(f" | {exp.get('location', '')} | {exp.get('role', '')}\t{exp.get('date', '')}")
            
            for bullet in exp.get("bullets", []):
                bp = doc.add_paragraph(bullet, style='List Bullet')
                bp.paragraph_format.space_after = Pt(2)
                bp.style.font.name = 'Calibri'
                bp.style.font.size = Pt(10)

    # Save to BytesIO
    target_stream = io.BytesIO()
    doc.save(target_stream)
    target_stream.seek(0)
    return target_stream
