from pathlib import Path
import re
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
    Table, TableStyle, Flowable, KeepTogether
)
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics

BASE = Path('/Users/nas/CEN4010 - Principles of Software Engineering/EVPolicies_FinalProject')
SRC = BASE / 'Final_Project_Report.md'
OUT = BASE / 'Final_Project_Report.pdf'

NAVY = colors.HexColor('#123B63')
BLUE = colors.HexColor('#1D5D8F')
LIGHT = colors.HexColor('#EAF2F8')
PALE = colors.HexColor('#F5F8FA')
DARK = colors.HexColor('#243746')
GREY = colors.HexColor('#52616B')
GREEN = colors.HexColor('#DFF0E6')
ORANGE = colors.HexColor('#FFF0D6')

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='ReportTitle', parent=styles['Title'], fontName='Helvetica-Bold', fontSize=19, leading=23, textColor=NAVY, alignment=TA_CENTER, spaceAfter=6))
styles.add(ParagraphStyle(name='Subtitle', parent=styles['Normal'], fontName='Helvetica', fontSize=10.5, leading=14, textColor=GREY, alignment=TA_CENTER, spaceAfter=14))
styles.add(ParagraphStyle(name='H1x', parent=styles['Heading1'], fontName='Helvetica-Bold', fontSize=14, leading=18, textColor=NAVY, spaceBefore=12, spaceAfter=7, keepWithNext=True))
styles.add(ParagraphStyle(name='H2x', parent=styles['Heading2'], fontName='Helvetica-Bold', fontSize=11.5, leading=15, textColor=BLUE, spaceBefore=9, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle(name='Bodyx', parent=styles['BodyText'], fontName='Helvetica', fontSize=9.2, leading=13.1, textColor=DARK, spaceAfter=6))
styles.add(ParagraphStyle(name='Smallx', parent=styles['BodyText'], fontName='Helvetica', fontSize=7.4, leading=9.3, textColor=DARK, spaceAfter=2))
styles.add(ParagraphStyle(name='TableHead', parent=styles['BodyText'], fontName='Helvetica-Bold', fontSize=7.2, leading=8.7, textColor=colors.white, alignment=TA_LEFT))
styles.add(ParagraphStyle(name='Caption', parent=styles['BodyText'], fontName='Helvetica-Oblique', fontSize=7.8, leading=10, textColor=GREY, alignment=TA_CENTER, spaceBefore=4, spaceAfter=8))
styles.add(ParagraphStyle(name='Callout', parent=styles['BodyText'], fontName='Helvetica', fontSize=8.8, leading=12, textColor=DARK, leftIndent=9, rightIndent=9, spaceBefore=3, spaceAfter=7))


def p(text, style='Bodyx'):
    text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    text = re.sub(r'`([^`]+)`', r'<font name="Courier">\1</font>', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', text)
    return Paragraph(text, styles[style])

class ArchitectureDiagram(Flowable):
    def __init__(self, kind):
        Flowable.__init__(self)
        self.kind = kind
        self.width = 7.0*inch
        self.height = 2.55*inch if kind == 'scenario' else 3.1*inch
    def box(self, c, x, y, w, h, text, fill=LIGHT, stroke=BLUE, fs=7.2):
        c.setFillColor(fill); c.setStrokeColor(stroke); c.setLineWidth(0.8)
        c.roundRect(x, y, w, h, 5, fill=1, stroke=1)
        c.setFillColor(DARK); c.setFont('Helvetica-Bold', fs)
        words = text.split(); lines=[]; line=''
        for word in words:
            trial = (line+' '+word).strip()
            if c.stringWidth(trial, 'Helvetica-Bold', fs) <= w-10: line=trial
            else:
                if line: lines.append(line)
                line=word
        if line: lines.append(line)
        total=len(lines)*9
        yy=y+h/2+total/2-8
        for line in lines:
            c.drawCentredString(x+w/2, yy, line); yy-=9
    def arrow(self, c, x1, y1, x2, y2, label=None):
        c.setStrokeColor(BLUE); c.setFillColor(BLUE); c.setLineWidth(1)
        c.line(x1,y1,x2,y2)
        import math
        a=math.atan2(y2-y1,x2-x1); L=6
        c.line(x2,y2,x2-L*math.cos(a-0.45),y2-L*math.sin(a-0.45))
        c.line(x2,y2,x2-L*math.cos(a+0.45),y2-L*math.sin(a+0.45))
        if label:
            c.setFillColor(GREY); c.setFont('Helvetica',6.5); c.drawCentredString((x1+x2)/2,(y1+y2)/2+5,label)
    def draw(self):
        c=self.canv; c.setFillColor(colors.white); c.roundRect(0,0,self.width,self.height,7,fill=1,stroke=0)
        c.setStrokeColor(colors.HexColor('#B8CBD9')); c.roundRect(0,0,self.width,self.height,7,fill=0,stroke=1)
        if self.kind == 'scenario':
            y=58; w=63; h=42; gap=10; xs=[18,18+w+gap,18+2*(w+gap),18+3*(w+gap),18+4*(w+gap),18+5*(w+gap)]
            labels=['Student /\npolicy question','Guidance or\nreport intake','Saved report +\nsources','AI candidate\noutput','Human review\n+ routing','Status, owner,\noutcome + audit']
            for x,t in zip(xs,labels): self.box(c,x,y,w,h,t)
            for i in range(len(xs)-1): self.arrow(c,xs[i]+w,y+h/2,xs[i+1],y+h/2)
            self.box(c,230,130,145,34,'Urgent control: fire, crime, access, battery concern',fill=ORANGE,stroke=colors.HexColor('#C47B00'),fs=7)
            self.arrow(c, xs[3]+w/2, y+h, 302,130)
            c.setFillColor(GREY); c.setFont('Helvetica-Oblique',7.2); c.drawCentredString(self.width/2,20,'AI proposes; authorized people decide. No automatic police contact or safety certification.')
        else:
            # Four-by-two layout keeps every component inside the page.
            xs=[16,138,260,382]; w=106; yt=184; yb=76; h=44
            self.box(c,xs[0],yt,w,h,'Student guidance\n& intake')
            self.box(c,xs[1],yt,w,h,'Policy + location\nsource registry')
            self.box(c,xs[2],yt,w,h,'Report + evidence\nstore')
            self.box(c,xs[3],yt,w,h,'AI assistance\nservice',fill=colors.HexColor('#E7EEF8'))
            self.box(c,xs[0],yb,w,h,'Human review +\nrouting workspace',fill=GREEN,stroke=colors.HexColor('#4B8B61'))
            self.box(c,xs[1],yb,w,h,'Status +\nnotifications')
            self.box(c,xs[2],yb,w,h,'Audit log',fill=colors.HexColor('#F0E6F7'),stroke=colors.HexColor('#7A4C93'))
            self.box(c,xs[3],yb,w,h,'Urgent escalation\ncontrol',fill=ORANGE,stroke=colors.HexColor('#C47B00'))
            for i in range(3): self.arrow(c,xs[i]+w,yt+h/2,xs[i+1],yt+h/2)
            self.arrow(c,xs[3]+w/2,yt, xs[0]+w/2,yb+h,'review')
            self.arrow(c,xs[0]+w,yb+h/2,xs[1],yb+h/2,'route')
            self.arrow(c,xs[2]+w/2,yt,xs[2]+w/2,yb+h,'events')
            self.arrow(c,xs[3]+w/2,yt,xs[3]+w/2,yb+h,'urgent')
            c.setFillColor(GREY); c.setFont('Helvetica-Oblique',7.2); c.drawCentredString(self.width/2,20,'Official sources and human-owned queues are external dependencies; every action is recorded.')

class NumberedCanvasMixin:
    pass

def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor('#D4DEE5')); canvas.setLineWidth(.5)
    canvas.line(doc.leftMargin, 0.48*inch, letter[0]-doc.rightMargin, 0.48*inch)
    canvas.setFont('Helvetica',7.5); canvas.setFillColor(GREY)
    canvas.drawString(doc.leftMargin, 0.29*inch, 'CEN4010 — EV Policies — Solution Architecture and Design')
    canvas.drawRightString(letter[0]-doc.rightMargin, 0.29*inch, f'Page {doc.page}')
    canvas.restoreState()

class ReportDoc(BaseDocTemplate):
    def __init__(self, filename):
        super().__init__(filename, pagesize=letter, leftMargin=.66*inch, rightMargin=.66*inch, topMargin=.62*inch, bottomMargin=.65*inch, title='CEN4010 Assignment 2 — EV Policies', author='Nas Reid')
        frame=Frame(self.leftMargin,self.bottomMargin,self.width,self.height,id='normal')
        self.addPageTemplates([PageTemplate(id='main',frames=frame,onPage=header_footer)])

text=SRC.read_text()
lines=text.splitlines()
story=[]
# title page
story += [Spacer(1,.35*inch), p('CEN4010 — Final Project', 'ReportTitle'), p('Solution Architecture and Design', 'ReportTitle'), p('EV Policies', 'ReportTitle'), Spacer(1,.08*inch), p('Nas Reid (nreid2016@fau.edu)', 'Subtitle'), p('Florida Atlantic University — Principles of Software Engineering', 'Subtitle'), Spacer(1,.3*inch)]
story.append(Spacer(1,.12*inch))
story.append(PageBreak())

# parse content excluding first title/design basis; custom sections
idx=0
while idx < len(lines):
    line=lines[idx].strip()
    if not line or line.startswith('CEN4010 — Assignment 2') or line in ['EV Policies','Author: Nas Reid (nreid2016@fau.edu)']:
        idx+=1; continue
    m=re.match(r'^(\d+\.(?:\d+)?|AI-Assisted Development and Validation Record|Sources)\s*(.*)$', line)
    if m:
        title=(m.group(1)+' '+m.group(2)).strip()
        story.append(p(title,'H1x'))
        idx+=1
        if title.startswith('2. Scenario Reference Diagram'):
            story.append(ArchitectureDiagram('scenario')); story.append(p('Figure 1. Scenario reference workflow showing trigger, sources, candidate processing, human review, routing, and outcome.', 'Caption'))
        if title.startswith('5. Solution Architecture Diagram'):
            story.append(ArchitectureDiagram('architecture')); story.append(p('Figure 2. Reference solution architecture for the bounded prototype.', 'Caption'))
        continue
    # convert labels / subheads
    if line in ['Change from Assignment 1','Operating context','Current workflow and problem trigger','Stakeholders and authority','2.1 Proof of Demand','Architecture responsibilities and interfaces','Information structures','Processing rules and control logic','Error and exception handling','Architecture alternatives considered','8.1 Recommended implementation order','8.2 Validation priorities and evidence','8.3 AI-assisted development boundaries','8.4 Requirements traceability and handoff']:
        story.append(p(line,'H2x')); idx+=1; continue
    if line.startswith('[Diagram:'):
        idx+=1; continue
    if re.match(r'^FR-\d+\s+—', line):
        req=[]
        while idx<len(lines) and re.match(r'^FR-\d+\s+—', lines[idx].strip()):
            a=lines[idx].strip(); idx+=1
            val=lines[idx].strip() if idx<len(lines) else ''; idx+=1
            ev=lines[idx].strip() if idx<len(lines) else ''; idx+=1
            req.append((a,val,ev))
            while idx<len(lines) and not lines[idx].strip(): idx+=1
        data=[[p('Requirement ID','TableHead'),p('Functional Requirement','TableHead'),p('Validation Question','TableHead'),p('Expected Evidence or Test Result','TableHead')]]
        for a,v,e in req:
            rid=a.split()[0]; desc=a[len(rid)+3:]
            data.append([p(rid,'Smallx'),p(desc,'Smallx'),p(v.replace('Validation: ',''),'Smallx'),p(e.replace('Expected evidence: ',''),'Smallx')])
        t=Table(data,colWidths=[.62*inch,2.37*inch,1.75*inch,1.65*inch],repeatRows=1)
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.3,colors.HexColor('#B7C7D2')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE]),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
        story.append(t); story.append(Spacer(1,8)); continue
    if re.match(r'^NFR-\d+\s+—', line):
        nfr=[]
        while idx<len(lines) and re.match(r'^NFR-\d+\s+—', lines[idx].strip()):
            a=lines[idx].strip(); idx+=1
            parts=a.split(' — ',1); rid=parts[0]; rest=parts[1] if len(parts)>1 else ''
            cat, sep, req=rest.partition(': ')
            nfr.append((rid,cat,req if sep else rest))
        data=[[p('Requirement ID','TableHead'),p('Category','TableHead'),p('Measurable Requirement','TableHead')]]
        for rid,cat,req in nfr: data.append([p(rid,'Smallx'),p(cat,'Smallx'),p(req,'Smallx')])
        t=Table(data,colWidths=[.75*inch,1.25*inch,4.39*inch],repeatRows=1)
        t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),NAVY),('VALIGN',(0,0),(-1,-1),'TOP'),('GRID',(0,0),(-1,-1),.3,colors.HexColor('#B7C7D2')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,PALE]),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
        story.append(t); story.append(Spacer(1,8)); continue
    if re.match(r'^\d+\.\s', line) or line.startswith('- '):
        story.append(p(line,'Bodyx')); idx+=1; continue
    # group ordinary paragraph until blank or heading/requirement
    buf=[line]; idx+=1
    while idx<len(lines):
        nxt=lines[idx].strip()
        if not nxt or re.match(r'^(\d+\.|FR-\d+|NFR-|AI-Assisted|Sources|Change from|Operating context|Current workflow|Stakeholders and|7\.|8\.)',nxt) or nxt.startswith('[Diagram:'):
            break
        buf.append(nxt); idx+=1
    story.append(p(' '.join(buf)))

# source note
story.append(Spacer(1,6)); story.append(p('Source note: The report is based on the Assignment 2 instructions supplied by the student and the extracted Assignment 1 PDF. The separately named canonical-architecture guide and grading-criteria document were not included in the supplied files, so the report maps directly to the requirements visible in the assignment brief and identifies the selected architecture, alternatives, controls, and validation evidence explicitly.', 'Smallx'))

doc=ReportDoc(str(OUT)); doc.build(story)
print(OUT)
