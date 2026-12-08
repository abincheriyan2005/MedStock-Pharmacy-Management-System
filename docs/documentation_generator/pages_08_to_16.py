# pages_08_to_16.py - Chapters 1 to 5 for MedStock Documentation
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from doc_helpers import (
    create_academic_table, create_callout_box, set_cell_background,
    set_cell_margins, set_cell_border
)

def build_page_08(doc):
    """PAGE 8: Chapter 1: Title of the Project & System Identity"""
    h = doc.add_heading("1. TITLE OF THE PROJECT", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(10)

    p1 = doc.add_paragraph(
        "The project is officially titled “MedStock – Pharmacy Management System”. The nomenclature “MedStock” is a "
        "portmanteau derived from “Medical” and “Stock”, encapsulating the application's dedicated focus on the computerized "
        "administration, tracking, and transactional governance of pharmaceutical inventory. The title reflects the system's "
        "core engineering domain: providing a structured digital repository and automated control layer for medical dispensaries, "
        "retail drug stores, and institutional healthcare pharmacies."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("1.1 Domain Taxonomy and System Identity", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "In the taxonomy of enterprise information systems, MedStock is categorized as an integrated Point of Sale (POS) and "
        "Inventory Management Information System (IMIS) tailored specifically to healthcare retail compliance. Unlike generic "
        "retail systems that manage uniform merchandise, pharmaceutical management software must strictly account for clinical "
        "attributes including chemical categories, therapeutic dosages, manufacturer identities, production batch numbers, and "
        "legally binding expiration dates. MedStock incorporates these healthcare-specific constraints directly into its database "
        "schema and operational controllers."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    h3 = doc.add_heading("1.2 Intended User Personas and Operational Roles", level=3)
    h3.paragraph_format.space_before = Pt(6)
    h3.paragraph_format.space_after = Pt(6)

    p3 = doc.add_paragraph(
        "MedStock is architected to serve distinct stakeholder roles within a pharmacy facility. The primary user personas include:"
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

    headers = ["User Persona", "Operational Responsibilities", "System Privileges in MedStock"]
    rows = [
        ["Chief Pharmacist / Admin", "Overall store governance, inventory adjustments, financial report analysis, vendor management", "Full administrative access to all 8 modules and database configurations"],
        ["Dispensing Chemist / Cashier", "Counter sales processing, prescription drug dispensation, billing receipt printing", "Access to POS Sales, Billing, and stock availability search"],
        ["Inventory Procurement Officer", "Supplier purchase orders, inbound consignment receiving, batch entry", "Access to Purchase Management, Supplier records, and Expiry Radar"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.7, 2.1])

def build_page_09(doc):
    """PAGE 9: Chapter 2: Introduction to Pharmacy Management Systems"""
    h = doc.add_heading("2. INTRODUCTION", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The healthcare sector in the twenty-first century has experienced unprecedented digital transformation. Within this ecosystem, "
        "pharmacies serve as the vital operational bridge between medical prescribers and patients. A Pharmacy Management System (PMS) "
        "is a specialized enterprise application designed to automate, streamline, and secure the complex operational workflows of "
        "pharmaceutical dispensing and inventory governance. In modern clinical environments, a PMS is not merely a bookkeeping "
        "convenience; it is a critical safety infrastructure that prevents medical errors, ensures regulatory compliance, and protects "
        "community health."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("2.1 Evolution of Pharmaceutical Data Management", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "Historically, pharmacy record-keeping relied exclusively on physical bound ledgers, paper prescription logs, and manual index cards. "
        "This manual paradigm suffered from inherent structural weaknesses: handwriting ambiguity could lead to severe medication errors; "
        "locating a specific patient transaction or batch number required tedious manual search through reams of physical records; and "
        "calculating aggregate weekly or monthly financial balances demanded laborious arithmetic that was highly vulnerable to human oversight."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    p3 = doc.add_paragraph(
        "The advent of personal computing in the late twentieth century introduced electronic spreadsheets and rudimentary desktop "
        "databases. While these represented a notable improvement over paper ledgers, they lacked multi-user concurrency controls, "
        "centralized security models, and automated transactional integrity. Today, modern web applications—such as MedStock—represent "
        "the state of the art in pharmacy management. By deploying a multi-tier client-server architecture accessed through standard web "
        "browsers, pharmacies achieve real-time synchronization across multiple dispensing terminals while maintaining strict centralized "
        "governance over sensitive inventory and financial records."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(8)

    create_callout_box(doc, "Regulatory and Safety Imperatives",
        "Pharmaceutical management systems must ensure strict auditability. Under Good Pharmacy Practice (GPP) standards, "
        "every drug transaction—from wholesale procurement to retail counter dispensation—must maintain an unbroken digital audit trail.",
        box_type="info"
    )

def build_page_10(doc):
    """PAGE 10: Problem Statement and Limitations of Existing Systems"""
    h = doc.add_heading("2.2 Problem Statement & Existing System Limitations", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Despite widespread awareness of digital computing, many small-to-medium retail pharmacies and community clinics continue "
        "to operate using antiquated manual processes or fragmented, non-specialized software tools such as spreadsheet files. "
        "This operational status quo introduces severe systemic bottlenecks that threaten business viability and compromise patient safety."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("2.3 Detailed Analysis of Existing System Deficiencies", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "Comprehensive empirical analysis of traditional pharmacy workflows reveals four primary categories of failure:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Failure Dimension", "Manifestation in Traditional Systems", "Operational & Clinical Impact"]
    rows = [
        ["Stock Inaccuracy & Discrepancies", "Manual stock counting and delayed ledger book reconciliation", "Frequent out-of-stock situations for critical emergency medicines; excessive over-ordering of slow-moving inventory."],
        ["Undetected Expiration of Drugs", "No automated expiry date surveillance; reliance on visual inspection of boxes", "Expired medications remain on shelves, risking accidental dispensation to patients and causing total financial loss."],
        ["Lack of Concurrency & Locking", "Standalone desktop files or shared network folders with no ACID locking", "Simultaneous sales at multiple counters cause race conditions, resulting in negative stock balances and phantom inventory."],
        ["Vulnerable Security & Audit Gaps", "Unencrypted text files, plain-text passwords, and shared administrative logins", "Susceptibility to unauthorized tampering, internal shrinkage, inventory theft, and failure to meet regulatory audits."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.6, 2.4, 2.3])

    p3 = doc.add_paragraph(
        "These structural limitations underscore the urgent academic and commercial necessity for an integrated web-based solution. "
        "Without an automated system that enforces transactional consistency at the database engine level, modern pharmacy operations "
        "remain exposed to unacceptable operational risks and financial leakage."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_11(doc):
    """PAGE 11: Proposed System Architecture & Core Advantages"""
    h = doc.add_heading("2.5 Proposed System — MedStock Solution", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "To decisively overcome the structural vulnerabilities of legacy pharmacy administration, this project develops and implements "
        "“MedStock”. MedStock is engineered from the ground up as a modern, multi-tier web application that unifies all pharmaceutical "
        "workflows—from wholesale vendor procurement to point-of-sale customer billing—into a centralized, real-time database-driven platform."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("2.6 Architectural Paradigm and Strategic Advantages", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "MedStock introduces significant technical innovations over traditional systems across multiple functional dimensions:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Capability Feature", "Traditional Pharmacy System", "MedStock Proposed Solution"]
    rows = [
        ["System Architecture", "Isolated desktop app or manual paper register", "Centralized Three-Tier Web Architecture on Apache Tomcat"],
        ["Inventory Synchronization", "Manual end-of-day tallying prone to errors", "Real-time automated decrement on sale and increment on purchase"],
        ["Concurrency Control", "None; simultaneous edits cause data loss", "Pessimistic row locking (SELECT ... FOR UPDATE) via MySQL InnoDB"],
        ["Expiry Date Monitoring", "Periodic manual box-by-box physical checks", "Automated SQL DATEDIFF calculation with 30-day visual warning badges"],
        ["User Authentication", "Shared master password or plain-text file", "Salted PBKDF2 cryptographic hashing with session fixation defense"],
        ["Reporting & Analytics", "Tedious manual calculation on ledger paper", "Instant dynamic aggregation for sales revenue, purchases, and valuation"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.3, 2.5])

    p3 = doc.add_paragraph(
        "By migrating the entire operational lifecycle to a browser-accessible web interface powered by Java Servlets and MySQL, "
        "MedStock provides zero-footprint client deployment: pharmacy staff require only a standard web browser on any networked desktop, "
        "laptop, or tablet to access their authorized functions seamlessly."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_12(doc):
    """PAGE 12: Chapter 3: Objectives & Chapter 4: Scope of the Project"""
    h = doc.add_heading("3. OBJECTIVES & 4. SCOPE OF THE PROJECT", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(6)

    h2_1 = doc.add_heading("3.1 Primary Technical and Functional Objectives", level=2)
    h2_1.paragraph_format.space_before = Pt(4)
    h2_1.paragraph_format.space_after = Pt(4)

    p1 = doc.add_paragraph(
        "The MedStock project was undertaken with specific engineering and operational objectives:"
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(2)

    p_obj = doc.add_paragraph(
        "1. Centralized Inventory Management: To maintain an accurate digital catalog of all pharmaceutical items, including brand names, categories, batch numbers, cost prices, selling prices, and real-time stock levels.\n"
        "2. Automated Transactional Point-of-Sale (POS): To provide an intuitive sales terminal that validates medicine availability, executes atomic stock decrements, and instantly generates itemized customer invoices.\n"
        "3. Wholesale Procurement Integration: To record supplier consignments accurately, increment physical inventory levels automatically, and track vendor financial liabilities.\n"
        "4. Proactive Expiration Surveillance: To implement continuous database-level surveillance that flags expired drugs and alerts staff to medicines expiring within thirty days.\n"
        "5. Cryptographic Security & Session Integrity: To protect administrative routes against unauthorized access using salted PBKDF2 password hashing, secure session management, and HTTP cache-control headers."
    )
    p_obj.paragraph_format.line_spacing = 1.15
    p_obj.paragraph_format.space_after = Pt(6)

    h2_2 = doc.add_heading("4.1 Functional Scope and System Boundaries", level=2)
    h2_2.paragraph_format.space_before = Pt(4)
    h2_2.paragraph_format.space_after = Pt(4)

    p2 = doc.add_paragraph(
        "The project scope encompasses all core operations required for a standalone community pharmacy, hospital dispensary, "
        "or multi-counter medical store operating within a local area network (LAN) or secure intranet:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(2)

    headers = ["Scope Dimension", "Included Within MedStock Scope", "Explicitly Out of Scope / Future Work"]
    rows = [
        ["Deployment Boundary", "Single pharmacy store with multi-counter LAN terminals", "Multi-branch regional enterprise franchise synchronization"],
        ["Payment Processing", "Recording of Cash, Card, and UPI settlement statuses", "Direct payment gateway bank API clearing protocols"],
        ["Product Identification", "Manual search and batch-number entry via web forms", "Automated optical barcode scanning hardware integration"],
        ["Prescription Management", "Customer name recording with dispensed medication items", "Electronic health record (EHR) digital doctor signature sync"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.5, 2.3])

def build_page_13(doc):
    """PAGE 13: Chapter 5: Software Specifications — Hardware Requirements"""
    h = doc.add_heading("5. SOFTWARE SPECIFICATIONS — HARDWARE ENVIRONMENT", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Software performance, responsiveness, and transactional stability are intrinsically linked to the physical hardware and "
        "network infrastructure upon which the application is deployed. MedStock is designed to run efficiently on modest commodity "
        "hardware, minimizing initial capital expenditures for small-to-medium pharmacy businesses while delivering enterprise-grade reliability."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("5.1 Hardware Sizing and System Configurations", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "The hardware environment is partitioned into the Server Host Node (which runs the Apache Tomcat 11 application server and "
        "MySQL database daemon) and the Client Workstation Nodes (which render the user interface via web browsers):"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Hardware Component", "Minimum Server Specification", "Recommended Production Server", "Client Terminal Spec"]
    rows = [
        ["Processor (CPU)", "Dual-Core x86-64 @ 2.0 GHz", "Quad-Core Intel Core i5 / AMD Ryzen 5 @ 3.2 GHz", "Dual-Core x86-64 @ 1.8 GHz"],
        ["System Memory (RAM)", "4 GB DDR3 / DDR4 RAM", "8 GB to 16 GB DDR4 RAM", "2 GB to 4 GB RAM"],
        ["Storage Space (Disk)", "10 GB free storage (HDD)", "50 GB free NVMe Solid-State Drive (SSD)", "1 GB free local storage"],
        ["Network Interface", "100 Mbps Fast Ethernet NIC", "1 Gbps Gigabit Ethernet LAN Interface", "Wi-Fi 802.11n or 100 Mbps LAN"],
        ["Display Resolution", "1024 x 768 pixels display", "1920 x 1080 Full HD Monitor", "1366 x 768 standard display"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.4, 1.6, 1.8, 1.5])

    h3 = doc.add_heading("5.1.1 Local Area Network (LAN) Topology", level=3)
    h3.paragraph_format.space_before = Pt(6)
    h3.paragraph_format.space_after = Pt(4)

    p3 = doc.add_paragraph(
        "In a typical pharmacy retail layout, the MedStock server is installed on a primary management desktop located in the administrative "
        "office or secure back room. Counter dispensing terminals communicate over a standard switched Ethernet LAN or secure WPA3 Wi-Fi "
        "intranet via TCP/IP. All client-server exchanges occur over standard HTTP/HTTPS protocols on port 8080 (or port 80/443), requiring "
        "zero proprietary network drivers or specialized router configurations."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_14(doc):
    """PAGE 14: Software Specifications — Core Development Environment"""
    h = doc.add_heading("5.2 SOFTWARE SPECIFICATIONS — CORE ENVIRONMENT", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The software architecture of MedStock relies on industry-standard, open-source enterprise technologies that provide "
        "high performance, active developer community support, and robust long-term maintainability. The core development and "
        "runtime stack was selected to adhere strictly to modern Jakarta EE standards."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    headers = ["Software Layer", "Technology & Version", "Vendor / Provider", "Specific Operational Role in MedStock"]
    rows = [
        ["Operating System", "Microsoft Windows 11 64-bit", "Microsoft Corporation", "Underlying host OS for development, compilation, and Tomcat server hosting"],
        ["Java Platform", "Java SE Development Kit (JDK) 26", "Oracle Corporation", "Provides Java compiler (javac), JVM runtime, and modern crypto libraries (HexFormat)"],
        ["Web Application Server", "Apache Tomcat 11.0.x", "Apache Software Foundation", "Compliant Jakarta EE 10 servlet container hosting compiled MedStock bytecode"],
        ["Relational Database", "MySQL Community Server 8.0/8.4", "Oracle Corporation", "ACID-compliant relational database management system with InnoDB storage engine"],
        ["Database Driver", "MySQL Connector/J 26.7.0", "Oracle Corporation", "High-performance Type 4 JDBC driver facilitating Java-to-MySQL network communication"],
        ["Code Editor / IDE", "Visual Studio Code 1.101+", "Microsoft Corporation", "Development IDE with Java Language Support, SQL tooling, and debugging extensions"],
        ["Version Control", "Git 2.51.x", "Software Freedom Conservancy", "Source code version tracking, branching, and codebase history management"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.3, 1.6, 1.4, 2.0])

    h2 = doc.add_heading("5.2.1 Rationale for Choosing Jakarta EE 10 & Tomcat 11", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(4)

    p2 = doc.add_paragraph(
        "Tomcat 11 is the premier open-source servlet container implementing the Jakarta Servlet 6.0 and Jakarta Server Pages 3.1 specifications. "
        "The migration from legacy Java EE (`javax.*`) to Jakarta EE (`jakarta.*`) ensures that MedStock aligns with contemporary enterprise Java standards. "
        "Tomcat 11 provides a non-blocking HTTP connector, fine-grained thread pooling, and automated session invalidation capabilities that "
        "guarantee high throughput during peak counter sales hours."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

def build_page_15(doc):
    """PAGE 15: Frontend Web Technologies Specification"""
    h = doc.add_heading("5.3 FRONTEND WEB TECHNOLOGIES SPECIFICATION", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The user interface layer of MedStock is engineered using vanilla web standards—HyperText Markup Language (HTML5), "
        "Cascading Style Sheets (CSS3), and modern JavaScript (ES6+). Deliberately avoiding heavy, transient third-party JavaScript "
        "frameworks (such as React, Angular, or Vue) ensures that MedStock achieves near-instantaneous page load times, consumes minimal "
        "client memory, and operates with zero client-side build compilation overhead."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("5.3.1 Semantic HTML5 Architecture", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(4)

    p2 = doc.add_paragraph(
        "MedStock templates utilize semantic HTML5 elements (`<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<table>`, `<form>`) "
        "to establish accessible, structured document object models. Form inputs strictly define HTML5 validation attributes (`required`, "
        "`type=\"number\"`, `step=\"0.01\"`, `min=\"0\"`, `autofocus`, `autocomplete`), enabling native browser-level input gating before any "
        "network request is dispatched to the Tomcat server."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(6)

    h2_2 = doc.add_heading("5.3.2 CSS3 Design Tokens and Layout Engine", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p3 = doc.add_paragraph(
        "All visual presentation is centralized in `css/style.css` (12,595 bytes). The design system employs CSS custom properties (variables) "
        "to maintain visual harmony across all screens. Layouts are constructed using CSS Grid and Flexbox, ensuring complete responsiveness "
        "across mobile screens, counter tablets, and large widescreen desktop monitors. Micro-animations, subtle box-shadows, and curated "
        "status color palettes provide an aesthetically pleasing, professional clinical user experience."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(6)

    headers = ["Frontend Technology", "Standard / Version", "Core Technical Capability in MedStock"]
    rows = [
        ["HTML5", "W3C Living Standard", "Semantic layout, modal dialog containers, client-side input constraint validation"],
        ["CSS3", "CSS Grid & Flexbox", "Modular design tokens, card containers, responsive sidebar navigation, print stylesheets"],
        ["JavaScript (ES6+)", "ECMAScript 2022", "Asynchronous Fetch API, DOM manipulation, JSON serialization, URL query parsing"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 1.8, 3.0])

def build_page_16(doc):
    """PAGE 16: Backend & Database Technologies Specification"""
    h = doc.add_heading("5.4 BACKEND & DATABASE SPECIFICATION", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The backend application and data persistence tiers provide the computational engine, transactional safety, and relational integrity "
        "of MedStock. Built on Java and MySQL, this layer processes HTTP business transactions, communicates with the database via "
        "JDBC Type 4 drivers, and generates sanitized JSON payloads for frontend consumption."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("5.4.1 Jakarta Servlet API 6.0 and JSP 3.1", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(4)

    p2 = doc.add_paragraph(
        "MedStock implements 10 specialized Java Servlets annotated with `@WebServlet` mappings. Servlets process client HTTP requests, "
        "enforce session authorization via `AuthFilter`, coordinate database transactions, and return standardized JSON responses. "
        "JavaServer Pages (JSP) serve as dynamic presentation wrappers that enforce server-side authentication gating before rendering "
        "the administrative navigation chrome and module containers."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(6)

    h2_2 = doc.add_heading("5.4.2 Java Database Connectivity (JDBC) & MySQL InnoDB", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p3 = doc.add_paragraph(
        "Database communication is orchestrated by `servlet.DatabaseConnection`, utilizing the official `com.mysql.cj.jdbc.Driver`. "
        "All queries execute through parameterized `PreparedStatement` objects, which guarantees absolute immunity against SQL Injection "
        "vulnerabilities. The MySQL database utilizes the InnoDB transactional storage engine, ensuring full ACID (Atomicity, Consistency, "
        "Isolation, Durability) compliance across multi-table inventory operations."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(6)

    headers = ["Backend Technology", "Namespace / Package", "Key Functionality in MedStock"]
    rows = [
        ["Jakarta Servlet 6.0", "jakarta.servlet.http.*", "Controller request mapping, parameter extraction, multi-threaded request dispatch"],
        ["Jakarta Filter API", "jakarta.servlet.Filter", "Centralized security firewall, unauthenticated request redirection, cache control"],
        ["JDBC 4.3 API", "java.sql.*", "Database connection lifecycle, PreparedStatement queries, transactional commit/rollback"],
        ["Java Cryptography", "java.security.*, javax.crypto.*", "SecureRandom salt generation, PBKDF2WithHmacSHA256 key derivation factory"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 1.8, 3.0])
