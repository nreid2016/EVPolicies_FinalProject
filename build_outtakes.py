from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

BASE = Path('/Users/nas/CEN4010 - Principles of Software Engineering/EVPolicies_FinalProject')
SRC = BASE / 'Final_Project_Outtakes.md'
OUT = BASE / 'Final_Project_Outtakes.pdf'
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='OutTitle', parent=styles['Title'], fontSize=18, leading=22, textColor=colors.HexColor('#123B63'), alignment=TA_CENTER, spaceAfter=18))
styles.add(ParagraphStyle(name='OutH1', parent=styles['Heading1'], fontSize=14, leading=18, textColor=colors.HexColor('#123B63'), spaceBefore=10, spaceAfter=7))
styles.add(ParagraphStyle(name='OutH2', parent=styles['Heading2'], fontSize=11, leading=14, textColor=colors.HexColor('#1D5D8F'), spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name='OutBody', parent=styles['BodyText'], fontSize=10, leading=14, textColor=colors.HexColor('#243746'), spaceAfter=8))

def esc(s):
    return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

story=[]
for line in SRC.read_text().splitlines():
    line=line.strip()
    if not line: continue
    if line.startswith('# '): story.append(Paragraph(esc(line[2:]), styles['OutTitle']))
    elif line.startswith('## '): story.append(Paragraph(esc(line[3:]), styles['OutH1']))
    elif line.startswith('### '): story.append(Paragraph(esc(line[4:]), styles['OutH2']))
    else: story.append(Paragraph(esc(line), styles['OutBody']))

doc=SimpleDocTemplate(str(OUT), pagesize=letter, leftMargin=.8*inch, rightMargin=.8*inch, topMargin=.7*inch, bottomMargin=.7*inch, title='Final Project Outtakes', author='Nas Reid')
doc.build(story)
print(OUT)
