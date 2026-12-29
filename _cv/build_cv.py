from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT, TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
                                TableStyle, HRFlowable, KeepTogether, NextPageTemplate, CondPageBreak, PageBreak)

import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
fd = os.path.join(HERE, "fonts") + "/"
md = fd
for n, f in [("C","Carlito-Regular"),("C-B","Carlito-Bold"),("C-I","Carlito-Italic"),("C-BI","Carlito-BoldItalic")]:
    pdfmetrics.registerFont(TTFont(n, fd+f+".ttf"))
registerFontFamily("C", normal="C", bold="C-B", italic="C-I", boldItalic="C-BI")
pdfmetrics.registerFont(TTFont("M", md+"DejaVuSansMono.ttf"))
pdfmetrics.registerFont(TTFont("M-B", md+"DejaVuSansMono-Bold.ttf"))
registerFontFamily("M", normal="M", bold="M-B", italic="M", boldItalic="M-B")

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "FelixPrado_CV_en.pdf")

BG = colors.HexColor("#0E141B")      # banner
ACC = colors.HexColor("#2DD4A7")     # accent on dark
ACC_D = colors.HexColor("#0B8F72")   # accent on white
INK = colors.HexColor("#1B2430")
GREY = colors.HexColor("#5C6673")
CODE = colors.HexColor("#F2F5F7")
RULE = colors.HexColor("#D8DEE5")
PW, PH = A4
LM = RM = 1.7*cm
FW = PW - LM - RM
CW = FW - 12                  # usable width inside frame padding
DATEW = 3.5*cm
BANNER_H = 5.0*cm

def S(n, **k):
    b = dict(fontName="C", fontSize=9.7, leading=12.8, textColor=INK); b.update(k)
    return ParagraphStyle(n, **b)

body = S("body", leading=14.2)
sec = S("sec", fontName="M-B", fontSize=9.4, leading=12, textColor=ACC_D)
role = S("role", fontName="C-B", fontSize=10.8, leading=13.2)
org = S("org", fontName="C-I", fontSize=9.4, leading=12, textColor=GREY)
date = S("date", fontName="M", fontSize=7.8, leading=11, textColor=ACC_D)
bul = S("bul", leftIndent=DATEW+9, bulletIndent=DATEW, spaceAfter=2.8, leading=13.6, bulletFontName="M-B", bulletFontSize=8, bulletColor=ACC_D)
stack = S("stack", fontName="M", fontSize=7.6, leading=11, textColor=GREY, leftIndent=DATEW+9, spaceBefore=7)
key = S("key", fontName="M-B", fontSize=8, leading=11.4, textColor=ACC_D)
val = S("val", fontSize=9.1, leading=11.6)
mn = S("mn", fontName="M-B", fontSize=12.5, leading=14, textColor=ACC_D)
ml = S("ml", fontSize=8.1, leading=9.8, textColor=GREY)
mono_s = S("mono_s", fontName="M", fontSize=8.3, leading=11.8)

def section(t, n):
    return [Spacer(1,7),
            Paragraph(f"<font color='#8A94A0'>{n:02d} /</font> {t}", sec),
            HRFlowable(width="100%", thickness=0.6, color=RULE, spaceBefore=3, spaceAfter=8)]

def entry(title, d, company, bullets, stk=None, stats=None):
    if stats:
        return [obi_entry(title, d, company, bullets, stk, stats)]
    t = Table([[Paragraph(d, date), [Paragraph(title, role), Paragraph(company, org)]]],
              colWidths=[DATEW, CW-DATEW], hAlign="LEFT")
    t.setStyle(TableStyle([("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),
                           ("TOPPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),0),
                           ("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(0,0),2.2)]))
    first = Paragraph(bullets[0], bul, bulletText="▸")
    stk_p = Paragraph("stack: "+stk, stack) if stk else None
    if len(bullets) == 1:
        blocks = [KeepTogether([t, Spacer(1,3), first] + ([stk_p] if stk_p else []))]
    else:
        blocks = [KeepTogether([t, Spacer(1,3), first])]
        for b in bullets[1:-1]:
            blocks.append(Paragraph(b, bul, bulletText="▸"))
        last = Paragraph(bullets[-1], bul, bulletText="▸")
        blocks.append(KeepTogether([last] + ([stk_p] if stk_p else [])))
    blocks.append(Spacer(1,10))
    return blocks

bul_in = S("bul_in", leftIndent=9, bulletIndent=0, spaceAfter=2.8, leading=13.6, bulletFontName="M-B", bulletFontSize=8, bulletColor=ACC_D)
stack_in = S("stack_in", fontName="M", fontSize=7.6, leading=11, textColor=GREY, leftIndent=9, spaceBefore=6)

def obi_entry(title, d, company, bullets, stk, stats):
    left = [Paragraph(d, date), Spacer(1,12)]
    for n, l in stats:
        left += [Paragraph(n, mn), Paragraph(l, ml), Spacer(1,9)]
    right = [Paragraph(title, role), Paragraph(company, org), Spacer(1,3)]
    right += [Paragraph(b, bul_in, bulletText="▸") for b in bullets]
    if stk: right.append(Paragraph("stack: "+stk, stack_in))
    t = Table([[left, right]], colWidths=[DATEW, CW-DATEW], hAlign="LEFT")
    t.setStyle(TableStyle([("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),
                           ("TOPPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),4),
                           ("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(0,0),2.2),
                           ("LEFTPADDING",(0,0),(0,0),0),("RIGHTPADDING",(0,0),(0,0),8)]))
    return t

def metrics():
    cells = [("12+","teams on the pipelines I built"),
             (">50%","faster pipeline runs, progressively"),
             ("50+","microservices on Kubernetes"),
             ("4","engineers led")]
    cw = (CW-DATEW)/4
    t = Table([[ [Paragraph(a, mn), Paragraph(b, ml)] for a,b in cells]], colWidths=[cw]*4, hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),CODE),
        ("LINEBEFORE",(0,0),(0,0),2,ACC_D),
        ("LEFTPADDING",(0,0),(-1,-1),7),("RIGHTPADDING",(0,0),(-1,-1),4),
        ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),
        ("VALIGN",(0,0),(-1,-1),"TOP")]))
    wrap = Table([["", t]], colWidths=[DATEW, CW-DATEW], hAlign="LEFT")
    wrap.setStyle(TableStyle([("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),
                              ("TOPPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),0)]))
    return wrap

def skills_block():
    rows = [("platform:", "Kubernetes · Helm · Kustomize · ArgoCD (GitOps) · KEDA · Docker · golden paths · self-service"),
            ("ci/cd:", "GitLab CI · GitHub Actions · Jenkins · Concourse · Azure DevOps · SAST · secret detection · image scanning"),
            ("infra:", "Terraform / OpenTofu · GCP · AWS · Azure · Linux"),
            ("observability:", "Prometheus · Grafana · OpenTelemetry · logging · SLOs"),
            ("dev:", "Java · Kotlin · Spring Boot · Python · Go · Bash · REST / OpenAPI · event-driven architecture"),
            ("ai:", "<b>Claude Certified</b> · AI agents · spec-driven development (SDD) · prompt engineering · daily use of Claude, ChatGPT, Gemini, Codex"),
            ("leadership:", "Servant leadership · Management 3.0 · career-path design · mentoring · remote distributed teams · Scrum · Kanban"),
            ("certs:", "Certified Kubernetes Application Developer (CKAD) · Claude Certified Associate Foundation · Claude Certified Architect Foundation (in progress)"),
            ("languages:", "Spanish (native) · English C1 (Cambridge CAE) · Italian B2 · French A2 · German A1")]
    t = Table([[Paragraph(k, key), Paragraph(v, val)] for k,v in rows], colWidths=[3.1*cm, CW-3.1*cm], hAlign="LEFT")
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),CODE),("LINEBEFORE",(0,0),(0,-1),2,ACC_D),
        ("LEFTPADDING",(0,0),(0,-1),8),("LEFTPADDING",(1,0),(1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),1.8),("BOTTOMPADDING",(0,0),(-1,-1),1.8),
        ("TOPPADDING",(0,0),(-1,0),6),("BOTTOMPADDING",(0,-1),(-1,-1),6),("VALIGN",(0,0),(-1,-1),"TOP")]))
    return t

def edu(d, title, sub):
    t = Table([[Paragraph(d, date), [Paragraph(title, S("et", fontName="C-B", fontSize=10, leading=12.5)), Paragraph(sub, org)]]],
              colWidths=[DATEW, CW-DATEW], hAlign="LEFT")
    t.setStyle(TableStyle([("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),
                           ("TOPPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),7),
                           ("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(0,0),2)]))
    return t

def footer_and_bg(c, doc):
    c.saveState()
    if doc.page == 1:
        c.setFillColor(BG); c.rect(0, PH-BANNER_H, PW, BANNER_H, stroke=0, fill=1)
        c.setFillColor(ACC); c.rect(0, PH-BANNER_H-0.12*cm, PW, 0.12*cm, stroke=0, fill=1)
        d = 3.3*cm
        cx, cy = PW - RM - 6 - d/2, PH - BANNER_H/2
        c.setFillColor(ACC); c.circle(cx, cy, d/2+0.08*cm, stroke=0, fill=1)
        c.drawImage(os.path.join(HERE, "assets", "photo_circle.png"), cx-d/2, cy-d/2, d, d, mask="auto")
        # header text
        c.setFillColor(colors.white); c.setFont("C-B", 30)
        c.drawString(LM+6, PH-1.95*cm, "Félix Prado")
        c.setFillColor(ACC); c.setFont("M-B", 11.5)
        c.drawString(LM+6, PH-2.8*cm, "> Platform & DevOps Engineer · Team Lead")
        c.setFillColor(colors.HexColor("#B8C2CC")); c.setFont("C", 10)
        c.drawString(LM+6, PH-3.4*cm, "Developer Experience · Kubernetes & GitOps · DevSecOps · AI agents for developer workflows")
        c.setFont("M", 7.8); c.setFillColor(colors.HexColor("#8FA0B0"))
        from reportlab.pdfbase.pdfmetrics import stringWidth
        ICON = colors.HexColor("#2DD4A7")
        TXT = colors.HexColor("#A9BCCB")
        def ic_mail(x, y):
            c.setStrokeColor(ICON); c.setLineWidth(0.9); c.setLineJoin(1)
            c.rect(x, y, 9, 6.4, stroke=1, fill=0)
            p = c.beginPath(); p.moveTo(x, y+6.4); p.lineTo(x+4.5, y+2.4); p.lineTo(x+9, y+6.4); c.drawPath(p, stroke=1, fill=0)
        def ic_web(x, y):
            c.setStrokeColor(ICON); c.setLineWidth(0.9)
            cx, cy, r = x+4.5, y+3.2, 3.6
            c.circle(cx, cy, r, stroke=1, fill=0)
            c.ellipse(cx-1.7, cy-r, cx+1.7, cy+r, stroke=1, fill=0)
            c.line(cx-r, cy, cx+r, cy)
        def ic_in(x, y):
            c.setFillColor(ICON); c.roundRect(x+0.5, y-0.2, 7.4, 7.4, 1.4, stroke=0, fill=1)
            c.setFillColor(BG); c.setFont("C-B", 5.8); c.drawCentredString(x+4.2, y+1.6, "in")
        def ic_pin(x, y):
            c.setStrokeColor(ICON); c.setLineWidth(0.9)
            p = c.beginPath(); p.moveTo(x+3.3, y-0.6); p.curveTo(x-1.8, y+3.6, x-0.2, y+7.2, x+3.3, y+7.2)
            p.curveTo(x+6.8, y+7.2, x+8.4, y+3.6, x+3.3, y-0.6); c.drawPath(p, stroke=1, fill=0)
            c.circle(x+3.3, y+4.2, 1.2, stroke=1, fill=0)
        x = LM+6; y = PH-4.25*cm
        c.setFont("M", 7.8)
        for icon, txt, url in [(ic_mail, "mail@felixprado.com", "mailto:mail@felixprado.com"),
                               (ic_web, "felixprado.com", "https://felixprado.com"),
                               (ic_in, "linkedin.com/in/felixprado", "https://www.linkedin.com/in/felixprado")]:
            icon(x, y-0.4)
            tx = x + 14
            w = stringWidth(txt, "M", 7.8)
            c.setFillColor(TXT); c.setFont("M", 7.8); c.drawString(tx, y, txt)
            c.setStrokeColor(TXT); c.setLineWidth(0.4); c.line(tx, y-1.6, tx+w, y-1.6)
            c.linkURL(url, (x, y-3, tx+w, y+8), relative=0, thickness=0)
            x = tx + w + 20
        y2 = PH-4.7*cm
        ic_pin(LM+6, y2-0.4)
        c.setFillColor(colors.HexColor("#8FA0B0")); c.setFont("M", 7.8)
        c.drawString(LM+6+14, y2, "Sevilla, Spain")
    else:
        c.setFillColor(BG); c.rect(0, PH-0.55*cm, PW, 0.55*cm, stroke=0, fill=1)
        c.setFillColor(ACC); c.rect(0, PH-0.62*cm, PW, 0.07*cm, stroke=0, fill=1)
    c.setFillColor(colors.HexColor("#8A94A0")); c.setFont("M", 7)
    c.drawString(LM+6, 0.7*cm, "Félix Prado — Platform & DevOps Engineer · Team Lead")
    c.drawRightString(PW-RM, 0.7*cm, f"{doc.page} / 2")
    c.restoreState()

doc = BaseDocTemplate(OUT, pagesize=A4,
    title="Félix Prado – Platform & DevOps Engineer · Team Lead", author="Félix Prado")
f1 = Frame(LM, 1.2*cm, FW, PH-BANNER_H-0.12*cm-1.2*cm-0.45*cm, id="f1")
f2 = Frame(LM, 1.0*cm, FW, PH-0.62*cm-1.0*cm-0.45*cm, id="f2")
doc.addPageTemplates([PageTemplate(id="first", frames=[f1], onPage=footer_and_bg, autoNextPageTemplate="later"),
                      PageTemplate(id="later", frames=[f2], onPage=footer_and_bg)])

s = []
s += section("profile", 1)
s.append(Paragraph(
    "Platform Engineer and Team Lead with 10+ years across software engineering and infrastructure. "
    "I build internal platforms and golden paths that remove friction for developers. My background as a backend developer shapes my focus on developer experience (DevEx): platforms teams adopt because they make their day-to-day easier. "
    "I lead as a servant leader: I coach engineers, co-design career paths, help hire and grow teams, and keep distributed teams autonomous and engaged. "
    "Currently focused on applying generative AI, agents and spec-driven development (SDD) in development teams.", body))
s += section("skills", 2)
s.append(skills_block())
s += section("experience", 3)
s += entry("Platform Engineer &amp; Team Lead", "Mar 2022 → now",
    "Mindcurv · Acquired by Accenture Song in 2025<br/>Remote · Client: major German DIY retailer",
    ["Lead a <b>team of 4 engineers</b> (DevOps, infrastructure, development) running the delivery platform of an e-commerce system with <b>50+ microservices on Kubernetes</b>.",
     "Created standardized <b>CI/CD and DevSecOps pipelines, adopted and still used by 12+ teams</b>; through continuous improvement, execution times have dropped by <b>more than 50%</b>.",
     "Pipeline scope: build and versioning (Maven, Gradle, Node), SAST, secret detection, dependency and container-image scanning, unit, E2E and contract testing (PACT).",
     "Built <b>golden paths</b>: standardized Dockerization, Helm/Kustomize packaging and GitOps delivery with ArgoCD, so teams ship autonomously without deep platform knowledge.",
     "With my team, defined Kafka SLIs and built the Java and Node libraries that applications integrate to report them. As part of the golden paths, created an <b>AI agent skill</b> that analyses each application’s Spring Boot version and Kafka setup to reduce adoption time.",
     "Observability with Prometheus and Grafana, API management with Anypoint Flex Gateway, Kubernetes optimization and support.",
     "Mentor engineers and run DevOps workshops on pipelines, Kubernetes and delivery practices."],
    "Kubernetes · Helm · Kustomize · ArgoCD · GitLab CI · GitHub Actions · Terraform · GCP · AWS · Prometheus · Grafana · Keycloak",
    stats=[("12+","teams on the pipelines I built"),(">50%","faster pipeline runs, progressively"),
           ("50+","microservices on Kubernetes"),("4","engineers led")])
s.append(PageBreak())
s += entry("Senior Software Engineer", "Jun 2021 → Mar 2022", "Solera · Sevilla, Spain",
    ["Backend architecture of <b>12+ microservices</b> providing data to several insurance tools and to mobile applications for a well-known truck manufacturer.",
     "Small team of two backend developers: built new features, maintained and fixed existing components, and improved monitoring across the software.",
     "Co-led the migration of the services from PCF to <b>Kubernetes on VMware Tanzu</b>, adapting pipelines and configuration with Concourse."],
    "Java · Spring Boot · MySQL · MongoDB · Docker · Kubernetes · Concourse")
s += entry("Senior Software Engineer &amp; Unit Lead", "Oct 2016 → May 2021", "Novatec · Granada, Spain · Automotive sector",
    ["Part of a major automotive project: development, deployment, monitoring and maintenance of components and applications on a <b>microservices architecture</b>.",
     "Full software lifecycle, from requirements to DevOps operations, in distributed Scrum and Kanban teams, with regular travel to Stuttgart.",
     "As <b>Unit Lead</b>: bridge between the company and a group of engineers, with career coaching, co-design of career paths, salary-raise budget and follow-up of their needs.",
     "Recruitment: assessed candidates and improved the interview process."],
    "Java · Kotlin · Spring Boot · PostgreSQL · DB2 · Docker · Kubernetes · Jenkins · Azure DevOps · Ansible")
s += entry("Software Developer &amp; Scrum Master", "Jul 2013 → Sep 2016", "Ericsson · Málaga, Spain",
    ["Development, analysis, testing and debugging of <b>SON-OM</b>, a multi-vendor (Ericsson, NSN, Huawei, Alcatel-Lucent) network management system for automatic optimization of GSM, WCDMA and LTE radio networks.",
     "Scrum Master for one team: prepared and moderated the ceremonies and acted as interface with other teams, the Product Owner and the Agile Manager."],
    "Java · Maven · MySQL · XML · GWT · Jenkins · Git · SVN · JIRA")
s += entry("Research Assistant", "Oct 2012 → Jul 2013", "Software Engineering Research Group, University of Málaga",
    ["<b>RESCUE project:</b> research on software architecture for the Internet of Things, with Web Services (WS-*) and Service Oriented Architecture.",
     "Orchestration of services over heterogeneous devices (motes, Raspberry Pi, .NET Gadgeteer)."])

s += section("education", 4)
def edu1(d, bold, rest):
    t = Table([[Paragraph(d, date), Paragraph(f"<b>{bold}</b> <font color='#5C6673'>· {rest}</font>", S("e1", fontSize=10, leading=12.5))]],
              colWidths=[DATEW, CW-DATEW], hAlign="LEFT")
    t.setStyle(TableStyle([("LEFTPADDING",(0,0),(-1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),0),
                           ("TOPPADDING",(0,0),(-1,-1),0),("BOTTOMPADDING",(0,0),(-1,-1),6),
                           ("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(0,0),2)]))
    return t
s.append(edu("2010 → 2012", "M.Sc. Computer Engineering", "Politecnico di Milano · T.I.M.E. double degree, English track · thesis on HTTP-CoAP for IoT"))
s.append(edu("2005 → 2010", "Telecommunication Engineering (Telematics)", "University of Seville · exchange year at Polytechnic University of Valencia"))

s += section("community · beyond work", 5)
lang = Table([[Paragraph("community:", key), Paragraph("Promoter of Agile Granada (events, talks and workshops on Agile, Scrum, Management 3.0) · digital-skills volunteer, Andalucía Compromiso Digital", val)],
              [Paragraph("hobbies:", key), Paragraph("<b>50+ half marathons</b> and <b>20 marathons</b>, alternating road and trail running · photography, history, psychology, economics", val)]],
             colWidths=[3.1*cm, CW-3.1*cm], hAlign="LEFT")
lang.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),CODE),("LINEBEFORE",(0,0),(0,-1),2,ACC_D),
        ("LEFTPADDING",(0,0),(0,-1),8),("LEFTPADDING",(1,0),(1,-1),0),("RIGHTPADDING",(0,0),(-1,-1),6),
        ("TOPPADDING",(0,0),(-1,-1),3.4),("BOTTOMPADDING",(0,0),(-1,-1),3.4),
        ("TOPPADDING",(0,0),(-1,0),8),("BOTTOMPADDING",(0,-1),(-1,-1),8),("VALIGN",(0,0),(-1,-1),"TOP")]))
s.append(lang)
doc.build(s)
