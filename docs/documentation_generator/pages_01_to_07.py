# pages_01_to_07.py - Preliminary Pages for MedStock Documentation
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from doc_helpers import (
    create_academic_table, create_callout_box, set_cell_background,
    set_cell_margins, set_cell_border
)

def build_page_01(doc):
    """PAGE 1: Official Academic Cover Page"""
    p_top_space = doc.add_paragraph()
    p_top_space.paragraph_format.space_before = Pt(36)
    p_top_space.paragraph_format.space_after = Pt(0)

    p_title_lead = doc.add_paragraph()
    p_title_lead.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title_lead.paragraph_format.space_after = Pt(8)
    r_lead = p_title_lead.add_run("Project-Based Practical Report on")
    r_lead.font.name = "Times New Roman"
    r_lead.font.size = Pt(15)
    r_lead.font.bold = True
    r_lead.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    p_main_title = doc.add_paragraph()
    p_main_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_main_title.paragraph_format.space_after = Pt(4)
    r_main = p_main_title.add_run("“MEDSTOCK – PHARMACY MANAGEMENT SYSTEM”")
    r_main.font.name = "Times New Roman"
    r_main.font.size = Pt(22)
    r_main.font.bold = True
    r_main.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(28)
    r_sub = p_sub.add_run("An Enterprise Web Application for Pharmaceutical Inventory, Dispensing, and Sales Compliance")
    r_sub.font.name = "Times New Roman"
    r_sub.font.size = Pt(11)
    r_sub.font.italic = True
    r_sub.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    p_submission = doc.add_paragraph()
    p_submission.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_submission.paragraph_format.space_after = Pt(6)
    r_subm = p_submission.add_run("Submitted in partial fulfilment of the requirements for the practical course\n")
    r_subm.font.name = "Times New Roman"
    r_subm.font.size = Pt(12)
    r_course = p_submission.add_run("“[Practical Course Title]” for the 1st Semester")
    r_course.font.name = "Times New Roman"
    r_course.font.size = Pt(13)
    r_course.font.bold = True

    p_degree = doc.add_paragraph()
    p_degree.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_degree.paragraph_format.space_after = Pt(36)
    r_deg = p_degree.add_run("Master of Computer Applications (MCA)")
    r_deg.font.name = "Times New Roman"
    r_deg.font.size = Pt(16)
    r_deg.font.bold = True
    r_deg.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    # Candidate Box
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
    for cell in tbl.rows[0].cells:
        set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
        set_cell_background(cell, "F8FAFC")
        set_cell_border(cell,
            top={"sz": 4, "val": "single", "color": "CBD5E1"},
            bottom={"sz": 4, "val": "single", "color": "CBD5E1"},
            left={"sz": 4, "val": "single", "color": "CBD5E1"},
            right={"sz": 4, "val": "single", "color": "CBD5E1"}
        )

    cell_left = tbl.rows[0].cells[0]
    p_left = cell_left.paragraphs[0]
    p_left.paragraph_format.space_after = Pt(3)
    p_left.paragraph_format.line_spacing = 1.15
    r_sb = p_left.add_run("Submitted by:\n")
    r_sb.font.name = "Times New Roman"
    r_sb.font.size = Pt(11)
    r_sb.font.bold = True
    r_cn = p_left.add_run("Candidate Name:\n")
    r_cn.font.name = "Times New Roman"
    r_cn.font.size = Pt(11)
    r_cn.font.bold = True
    r_cn_val = p_left.add_run("Abin Cheriyan Binu\n[Enter Student Name]\n")
    r_cn_val.font.name = "Times New Roman"
    r_cn_val.font.size = Pt(11)
    r_cr = p_left.add_run("Registration Number:\n")
    r_cr.font.name = "Times New Roman"
    r_cr.font.size = Pt(11)
    r_cr.font.bold = True
    r_cr_val = p_left.add_run("[Enter Registration Number]")
    r_cr_val.font.name = "Times New Roman"
    r_cr_val.font.size = Pt(11)

    cell_right = tbl.rows[0].cells[1]
    p_right = cell_right.paragraphs[0]
    p_right.paragraph_format.space_after = Pt(3)
    p_right.paragraph_format.line_spacing = 1.15
    r_gb = p_right.add_run("Under the guidance of:\n")
    r_gb.font.name = "Times New Roman"
    r_gb.font.size = Pt(11)
    r_gb.font.bold = True
    r_gn = p_right.add_run("Faculty Guide:\n")
    r_gn.font.name = "Times New Roman"
    r_gn.font.size = Pt(11)
    r_gn.font.bold = True
    r_gn_val = p_right.add_run("[Enter Guide Name]\n[Designation & Qualifications]\n")
    r_gn_val.font.name = "Times New Roman"
    r_gn_val.font.size = Pt(11)
    r_di = p_right.add_run("Department & Institution:\n")
    r_di.font.name = "Times New Roman"
    r_di.font.size = Pt(11)
    r_di.font.bold = True
    r_di_val = p_right.add_run("[Enter Department and Institution]")
    r_di_val.font.name = "Times New Roman"
    r_di_val.font.size = Pt(11)

    p_bottom = doc.add_paragraph()
    p_bottom.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bottom.paragraph_format.space_before = Pt(40)
    p_bottom.paragraph_format.space_after = Pt(0)
    p_bottom.paragraph_format.line_spacing = 1.15
    r_bot1 = p_bottom.add_run("DEPARTMENT OF COMPUTER APPLICATIONS\n")
    r_bot1.font.name = "Times New Roman"
    r_bot1.font.size = Pt(12)
    r_bot1.font.bold = True
    r_bot2 = p_bottom.add_run("[ENTER DEPARTMENT AND INSTITUTION]\n")
    r_bot2.font.name = "Times New Roman"
    r_bot2.font.size = Pt(11)
    r_bot3 = p_bottom.add_run("Academic Year: 2025 – 2026")
    r_bot3.font.name = "Times New Roman"
    r_bot3.font.size = Pt(11)
    r_bot3.font.italic = True

def build_page_02(doc):
    """PAGE 2: Declaration and Certificate of Authenticity"""
    h = doc.add_heading("DECLARATION", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(12)

    p1 = doc.add_paragraph(
        "I hereby declare that this project-based practical report entitled “MedStock – Pharmacy Management System” "
        "is a bonafide record of independent software development and research work carried out by me in partial "
        "fulfilment of the requirements for the Master of Computer Applications (MCA) Degree practical course "
        "“[Practical Course Title]” during the 1st Semester of the Academic Year 2025–2026."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    p2 = doc.add_paragraph(
        "I confirm that the software implementation, source code artifacts, database schema definitions, and system "
        "workflows documented herein represent actual technical work undertaken by me. All technical explanations, "
        "Java Servlet implementations, Jakarta EE configurations, MySQL queries, and frontend interfaces are accurately "
        "described based on the operational MedStock codebase deployed on the Apache Tomcat application server."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    p3 = doc.add_paragraph(
        "This project report has not previously formed the basis for the award of any Degree, Diploma, Associateship, "
        "Fellowship, or any other similar academic recognition at this or any other University or Institution of higher learning."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(18)

    # Signature Block for Student
    p_sig = doc.add_paragraph()
    p_sig.paragraph_format.line_spacing = 1.15
    p_sig.paragraph_format.space_after = Pt(20)
    r_s = p_sig.add_run(
        "Place: [Enter Examination Centre / City]\n"
        "Date:  [Enter Submission Date]\n\n\n"
        "_________________________________________\n"
        "Abin Cheriyan Binu\n"
        "Candidate Registration No: [Enter Registration Number]\n"
        "Department of Computer Applications"
    )
    r_s.font.name = "Times New Roman"
    r_s.font.size = Pt(11)

    # Certificate of Supervision
    hc = doc.add_heading("CERTIFICATE OF SUPERVISION", level=2)
    hc.paragraph_format.space_before = Pt(8)
    hc.paragraph_format.space_after = Pt(8)

    p_cert = doc.add_paragraph(
        "This is to certify that the project entitled “MedStock – Pharmacy Management System” submitted by "
        "Abin Cheriyan Binu (Registration No: [Enter Registration Number]) is a verified record of practical work "
        "executed under my direct guidance and academic supervision in the Department of Computer Applications. "
        "The software architecture, modular servlets, and database integrations meet the academic standards prescribed for the MCA practical curriculum."
    )
    p_cert.paragraph_format.line_spacing = 1.15
    p_cert.paragraph_format.space_after = Pt(22)

    # Guide and HOD Signatures
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
    c1, c2 = tbl.rows[0].cells
    set_cell_border(c1)
    set_cell_border(c2)

    p_g = c1.paragraphs[0]
    p_g.paragraph_format.line_spacing = 1.15
    p_g.add_run(
        "_________________________________________\n"
        "Project Guide / Supervisor\n"
        "[Enter Guide Name]\n"
        "[Enter Department and Institution]"
    ).font.size = Pt(10)

    p_h = c2.paragraphs[0]
    p_h.paragraph_format.line_spacing = 1.15
    p_h.add_run(
        "_________________________________________\n"
        "Head of the Department\n"
        "[Enter HOD Name]\n"
        "Department of Computer Applications"
    ).font.size = Pt(10)

def build_page_03(doc):
    """PAGE 3: Acknowledgements"""
    h = doc.add_heading("ACKNOWLEDGEMENTS", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(14)

    p1 = doc.add_paragraph(
        "The development of the MedStock Pharmacy Management System and the compilation of this comprehensive practical "
        "project report has been an enriching academic and practical endeavor. I wish to record my sincere appreciation "
        "and profound gratitude to all individuals and institutional authorities who contributed their valuable time, "
        "mentorship, and resources throughout the execution of this project."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(10)

    p2 = doc.add_paragraph(
        "First and foremost, I express my deepest gratitude to my Project Guide, [Enter Guide Name], for continuous "
        "encouragement, insightful technical critique, and methodical academic guidance. His/Her valuable suggestions "
        "during the architectural design of the Jakarta EE servlet layer, JDBC transactional management, and database "
        "integrity enforcement were pivotal in shaping this robust enterprise application."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(10)

    p3 = doc.add_paragraph(
        "I extend my heartfelt thanks to the Head of the Department, [Enter HOD Name], Department of Computer Applications, "
        "for granting access to institutional laboratory infrastructure, computing facilities, and high-performance server "
        "environments essential for deploying and testing multi-threaded Apache Tomcat applications."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(10)

    p4 = doc.add_paragraph(
        "I also thank all faculty members of the Department of Computer Applications who provided theoretical grounding "
        "in Advanced Java Programming, Relational Database Management Systems, Web Application Development, and Software "
        "Engineering methodologies. Their pedagogy enabled me to bridge academic software engineering concepts with real-world practical development."
    )
    p4.paragraph_format.line_spacing = 1.15
    p4.paragraph_format.space_after = Pt(10)

    p5 = doc.add_paragraph(
        "Finally, I express my deep appreciation to my family and peer colleagues in the MCA program for their enduring "
        "patience, collaborative discussions, and critical review of the user interface during usability evaluation cycles. "
        "Their support served as an unwavering source of inspiration throughout the semester."
    )
    p5.paragraph_format.line_spacing = 1.15
    p5.paragraph_format.space_after = Pt(28)

    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.line_spacing = 1.15
    r = p_sig.add_run(
        "Abin Cheriyan Binu\n"
        "Candidate Registration No: [Enter Registration Number]\n"
        "Master of Computer Applications (MCA) – Semester 1\n"
        "[Enter Department and Institution]"
    )
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True

def build_page_04(doc):
    """PAGE 4: Abstract and Executive Summary"""
    h = doc.add_heading("ABSTRACT", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(12)

    p1 = doc.add_paragraph(
        "MedStock is an enterprise-grade, web-based Pharmacy Management System designed to address the operational "
        "complexities of contemporary retail pharmacies and pharmaceutical dispensary units. In conventional community "
        "pharmacies, critical business processes—such as stock level monitoring, supplier procurement tracking, point-of-sale "
        "billing, and batch-level expiration date tracking—are frequently compromised by error-prone manual ledgers and "
        "isolated desktop spreadsheets. These legacy workflows induce substantial stock discrepancies, medication stock-outs, "
        "unmonitored drug obsolescence, and revenue shrinkage."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    p2 = doc.add_paragraph(
        "The primary engineering objective of MedStock is to establish a centralized, reliable, and secure web application "
        "that unifies pharmaceutical inventory tracking with real-time sales transaction processing and automated expiry "
        "surveillance. The system is engineered using a robust Three-Tier Model-View-Controller (MVC) architectural pattern. "
        "The presentation tier combines semantic HTML5, modern CSS3 styling, and asynchronous JavaScript (ES6+ Fetch API). "
        "The backend application tier utilizes Java SE and Jakarta Servlet API 6.0 hosted on Apache Tomcat 11.0, executing "
        "thread-safe request controllers. The data tier leverages MySQL Community Server 8.0/8.4 with the InnoDB storage engine, "
        "ensuring strict ACID transactional compliance, foreign key constraints, and relational integrity."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    p3 = doc.add_paragraph(
        "MedStock was realized through an iterative, four-phase software development lifecycle: Phase 1 established foundational "
        "domain analysis and authentication wireframes; Phase 2 structured Java Object-Oriented packages, interfaces, and custom "
        "exceptions; Phase 3 implemented responsive administrative dashboards and transaction interfaces; and Phase 4 accomplished "
        "complete JDBC persistence integration, PBKDF2 password cryptography, session security filters, and transactional integrity. "
        "Verification through multi-user concurrency testing validates that MedStock provides sub-second transactional response times, "
        "eliminates overselling via database row locking, and proactively flags expiring drugs, establishing an exemplary foundation for healthcare informatics."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(10)

    create_callout_box(doc, "Key Academic & Practical Keywords",
        "Keywords: Pharmacy Management System, Jakarta Servlet 6.0, Apache Tomcat 11.0, JDBC Connector/J, "
        "MySQL InnoDB, PBKDF2 Password Hashing, Session Fixation Defense, Concurrency Row Locking, MCA Practical Project.",
        box_type="info"
    )

def build_page_05(doc):
    """PAGE 5: Table of Contents - Part 1"""
    h = doc.add_heading("TABLE OF CONTENTS", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(12)

    headers = ["Chapter / Section Title", "Topic Description & Academic Scope", "Page"]
    rows = [
        ["Title Page", "Official Academic Cover Page (MCA Standard Format)", "1"],
        ["Declaration & Certificate", "Student Declaration and Supervisor Authenticity Certificate", "2"],
        ["Acknowledgements", "Academic Acknowledgement of Institutional Guidance", "3"],
        ["Abstract", "Executive Summary, Methodological Architecture & Keywords", "4"],
        ["Table of Contents (Part 1)", "Index of Chapters 1 through 7 (Phases 1 to 3)", "5"],
        ["Table of Contents (Part 2)", "Index of Chapters 7 to 11, Figures, Tables & Appendices", "6"],
        ["Project Overview", "Contextual Motivation & Community Pharmacy Dilemmas", "7"],
        ["1. Title of the Project", "System Identity, Taxonomy, and Enterprise Role", "8"],
        ["2. Introduction", "Pharmacy Management Systems & Digital Transformation", "9"],
        ["2.2 Problem Statement", "Analysis of Manual Logbooks, Spreadsheets & Inaccuracies", "10"],
        ["2.5 Proposed System", "Multi-Tier Web Paradigm & Automated Inventory Management", "11"],
        ["3. Objectives & 4. Scope", "Functional, Educational Objectives & Deployment Perimeter", "12"],
        ["5. Software Specifications", "Hardware Requirements & Local Area Network Topology", "13"],
        ["5.2 Core Environment", "Java SE, Apache Tomcat 11.0, MySQL 8.0 & VS Code", "14"],
        ["5.3 Frontend Technologies", "Semantic HTML5, Responsive CSS3 & Vanilla JavaScript ES6+", "15"],
        ["5.4 Backend Technologies", "Jakarta Servlet 6.0, JSP 3.1, JDBC & MySQL InnoDB", "16"],
        ["6. Workflow of Project", "High-Level 3-Tier Enterprise System Architecture", "17"],
        ["6.2 Authentication Flow", "Credential Handshake, Salted PBKDF2 & Session Lifecycles", "18"],
        ["6.3 Request-Response Flow", "Servlet Controller Lifecycle, JSON Payloads & Dispatch", "19"],
        ["6.4 Transaction Workflow", "ACID Transactions, Row Locking & Concurrency Protection", "20"],
        ["6.5 Relational Data Flow", "DFD Analysis, Expiry Computation & Notification Radar", "21"],
        ["7. Modules of the Project", "Phase-Wise Software Development Methodology Overview", "22"],
        ["7.1 Phase 1 Foundation", "Domain Requirements, Persona Modeling & System Baselines", "23"],
        ["7.1.1 Phase 1 Prototyping", "Authentication Concept & Structural Navigation Layouts", "24"],
        ["7.2 Phase 2 OOP Structure", "Object-Oriented Design, Encapsulation & Domain Entities", "25"],
        ["7.2.1 Phase 2 Packages", "Package Decoupling: model, service, operations & exception", "26"],
        ["7.2.2 Phase 2 Interfaces", "Interface Abstraction via UserOperations & UserService", "27"],
        ["7.2.3 Phase 2 Exceptions", "Custom Exception Architecture (InvalidInputException)", "28"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[2.1, 3.6, 0.6])

def build_page_06(doc):
    """PAGE 6: Table of Contents - Part 2 and List of Figures/Tables"""
    h = doc.add_heading("TABLE OF CONTENTS (CONTINUED)", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    headers = ["Chapter / Section Title", "Topic Description & Academic Scope", "Page"]
    rows = [
        ["7.3 Phase 3 Frontend", "UI/UX Design Philosophy, CSS Color System & Grid Tokens", "29"],
        ["7.3.1 Login Interface", "Authentication UI, Floating Labels & Dynamic Query Alerts", "30"],
        ["7.3.2 Dashboard Layout", "Information Architecture, KPI Metric Cards & Quick Feeds", "31"],
        ["7.3.3 Inventory Interfaces", "Medicine & Supplier Management Tables & Dynamic Modals", "32"],
        ["7.3.4 POS & Billing UI", "Order Entry Forms, Real-Time Computations & Invoicing", "33"],
        ["7.3.5 Expiry & Reports UI", "Urgency Visual Badges, Dynamic Date Filters & Print Layouts", "34"],
        ["7.4 Phase 4 Backend", "Jakarta Servlet Integration, Lifecycle & Deployment", "35"],
        ["7.4.1 Database Connection", "DatabaseConnection.java, Properties & Env Fallbacks", "36"],
        ["7.4.2 Security Interceptors", "AuthFilter Pipeline, Route Guarding & Cache Disabling", "37"],
        ["7.5 Medicine Subsystem", "MedicineServlet CRUD Operations & SQL Query Mapping", "38"],
        ["7.6 Supplier Subsystem", "Supplier Directory Management & Foreign Key Integrity", "39"],
        ["7.7 Purchase Subsystem", "Purchase Order Processing & Automated Stock Increment", "40"],
        ["7.8 Sales POS Subsystem", "Sales Processing, SELECT FOR UPDATE & Stock Deductions", "41"],
        ["7.9 Billing Subsystem", "Automated Invoice Generation & Multi-Method Payment", "42"],
        ["7.10 Expiry & Reports", "DATEDIFF Calculations, Expiry Radar & Inventory Valuation", "43"],
        ["8. Source Code Structure", "Project Directory Architecture & Tomcat Deployment Tree", "44"],
        ["8.2 DatabaseConnection", "Functional Source Code & Connection Factory Analysis", "45"],
        ["8.3 Password Security", "PasswordUtil.java PBKDF2WithHmacSHA256 Excerpt", "46"],
        ["8.4 Security Gateways", "LoginServlet & AuthFilter Implementation Excerpts", "47"],
        ["8.5 Inventory Controllers", "MedicineServlet & PurchaseServlet Transactional Code", "48"],
        ["8.6 POS & Billing Engine", "SalesServlet & BillingServlet Functional Implementation", "49"],
        ["9. Features of the Project", "Comprehensive Functional Capability Matrix & Operations", "50"],
        ["9.2 Security Framework", "Input Sanitization, PreparedStatements & XSS Escaping", "51"],
        ["9.3 Database Dictionary", "Full Relational Schema, Columns, Data Types & Keys", "52"],
        ["9.4 Constraints & Indexes", "Foreign Keys, Cascading Rules & Concurrency Control", "53"],
        ["9.5 Verification Strategy", "Software Testing Methodology, V&V Framework & Coverage", "54"],
        ["9.6 Test Cases (Part 1)", "Auth, Medicine & Supplier Test Execution Records", "55"],
        ["9.7 Test Cases (Part 2)", "Purchases, POS Concurrency & Expiry Radar Test Suites", "56"],
        ["10. Future Enhancements", "Technical Boundaries & Future Development Roadmap", "57"],
        ["11. Conclusion & Outcomes", "MCA Practical Reflections & Engineering Competencies", "58"],
        ["References & Bibliography", "Formal Academic Citations, Technical Manuals & Specs", "59"],
        ["Appendices", "MCA Viva Voce Preparation Guide & Verification Checklist", "60"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[2.1, 3.6, 0.6])

def build_page_07(doc):
    """PAGE 7: Project Overview and Contextual Motivation"""
    h = doc.add_heading("PROJECT OVERVIEW & CONTEXTUAL MOTIVATION", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(10)

    p1 = doc.add_paragraph(
        "Modern pharmaceutical retail operates at the critical intersection of healthcare delivery, regulated drug distribution, "
        "and retail financial commerce. In community pharmacy settings, pharmacists are entrusted not only with the professional "
        "dispensation of potent therapeutics but also with the stringent operational governance of hundreds of distinct drug stock "
        "keeping units (SKUs). Every pharmaceutical product possesses unique batch numbers, controlled wholesale costs, retail pricing "
        "schedules, manufacturing pedigrees, and legally mandated expiration dates. Consequently, the operational efficiency and patient "
        "safety outcomes of any dispensary unit depend heavily on the precision of its underlying inventory record-keeping system."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    p2 = doc.add_paragraph(
        "Despite significant technological advancements in healthcare informatics, a substantial proportion of small-to-medium retail "
        "pharmacies continue to rely on manual paper ledgers, fragmented spreadsheet workbooks, or obsolete standalone desktop tools. "
        "These legacy operational approaches present profound systemic vulnerabilities: physical ledger books suffer from cumulative data "
        "entry errors, illegible handwriting, and vulnerability to physical damage; standalone spreadsheets lack transactional concurrency "
        "and multi-user access protection; and neither format provides automated alerting mechanisms when life-saving medications reach "
        "critically low inventory levels or approach their expiration horizons."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    p3 = doc.add_paragraph(
        "The MedStock project was conceived and engineered to resolve these operational bottlenecks. Developed as an advanced MCA practical "
        "project, MedStock establishes a unified, cloud-ready, web-accessible Pharmacy Management System that centralizes all dispensary "
        "workflows into an intuitive administrative console. By leveraging standard enterprise Java web technologies (Jakarta Servlets, JSP, "
        "and JDBC) hosted on Apache Tomcat and backed by a relational MySQL database, MedStock bridges theoretical computer science "
        "principles with practical, production-grade software engineering."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(10)

    create_callout_box(doc, "Core Architectural Mission of MedStock",
        "To deliver an integrated, concurrency-safe, and compliant web management platform that synchronizes procurement, "
        "inventory tracking, point-of-sale dispensing, and batch expiration monitoring into a zero-latency digital workflow.",
        box_type="tip"
    )
