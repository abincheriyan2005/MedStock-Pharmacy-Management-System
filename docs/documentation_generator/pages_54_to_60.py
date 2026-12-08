# pages_54_to_60.py - Testing, Future Enhancements, Conclusion, References, Appendices
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from doc_helpers import (
    create_academic_table, create_callout_box, create_code_block,
    set_cell_background, set_cell_margins, set_cell_border
)

def build_page_54(doc):
    """PAGE 54: System Verification & Test Methodology"""
    h = doc.add_heading("9.5 SYSTEM VERIFICATION & TESTING METHODOLOGY", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Software testing is an essential verification and validation (V&V) activity that establishes software reliability, correctness, "
        "and security compliance. In the MCA practical curriculum, rigorous empirical testing demonstrates that the developed application "
        "fulfills its stated functional requirements and handles anomalous edge cases gracefully."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("9.5.1 Multi-Tiered Testing Strategy", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "MedStock was verified through a structured, multi-level testing methodology encompassing four distinct testing tiers:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Testing Tier", "Scope of Evaluation in MedStock", "Testing Tools & Execution Strategy"]
    rows = [
        ["Unit Testing", "Individual Java classes and methods (e.g. PasswordUtil.hashPassword, PasswordUtil.verifyPassword, JsonUtil.escape)", "Isolated Java test runners and assert statements verifying cryptographic and string logic."],
        ["Integration Testing", "Interaction between Servlet controllers, DatabaseConnection factory, and MySQL database daemon", "HTTP request dispatching verifying JDBC transaction commit/rollback and foreign key cascade behaviors."],
        ["Boundary Value Analysis", "Extreme numerical inputs (e.g. negative prices, zero stock, sales exceeding inventory, leap-year expiry dates)", "Form constraint injection testing server-side input rejection and HTTP 400/409 status returns."],
        ["Security & Penetration", "Authentication bypass, SQL injection attempts, session fixation, and browser Back-button caching", "Simulated unauthenticated GET/POST requests, SQL injection strings (' OR '1'='1), and expired cookie testing."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.5, 2.3])

    p3 = doc.add_paragraph(
        "All test suites were executed against the live application deployed on Apache Tomcat 11.0 with MySQL 8.0. The following test "
        "execution matrices document the exact test cases, inputs, expected results, actual observations, and pass/fail statuses."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_55(doc):
    """PAGE 55: Comprehensive Test Cases & Execution Results (Part 1)"""
    h = doc.add_heading("9.6 COMPREHENSIVE TEST CASES & RESULTS (PART 1)", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(4)

    p1 = doc.add_paragraph(
        "Table 9.1 documents empirical test execution results for Authentication, Medicine Catalog, and Supplier Management modules."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(3)

    headers = ["Test ID", "Module", "Test Input / User Action", "Expected Result", "Actual Result", "Status"]
    rows = [
        ["TC-01", "Auth", "Submit valid admin credentials (admin / admin123)", "Authenticates, upgrades hash, redirects to /dashboard.jsp", "Redirects to dashboard.jsp; session initialized", "PASS"],
        ["TC-02", "Auth", "Submit invalid password (admin / wrongpass)", "Blocks login, redirects to login.html?error=InvalidCredentials", "Displays red alert: 'Invalid username or password'", "PASS"],
        ["TC-03", "Auth", "Submit empty username with populated password", "HTML5 client gating blocks submit; server redirects UsernameRequired", "Gated at browser and server level", "PASS"],
        ["TC-04", "Auth", "Attempt direct URL access to /dashboard.jsp without login", "AuthFilter intercepts, blocks page, redirects to login.html", "Redirects to login.html?error=SessionExpired", "PASS"],
        ["TC-05", "Auth", "Click Logout button, then press browser Back button", "Cached page not displayed; live request redirected to login", "Cache-control headers prevent back-button cache", "PASS"],
        ["TC-06", "Medicine", "Add new medicine with valid fields (Amoxicillin 500mg)", "Inserts into medicines table; returns success JSON", "Record inserted; table refreshes dynamically", "PASS"],
        ["TC-07", "Medicine", "Add medicine with negative selling price (-50.00)", "Server-side validation rejects with HTTP 400 Bad Request", "Rejects input with explicit error message", "PASS"],
        ["TC-08", "Medicine", "Search medicine catalog with keyword 'parac'", "Queries LIKE '%parac%'; filters table in real-time", "Returns only Paracetamol matching records", "PASS"],
        ["TC-09", "Medicine", "Update existing medicine stock quantity from 50 to 100", "Executes UPDATE query; reflects immediately in dashboard", "Stock updated; dashboard KPI card reflects new total", "PASS"],
        ["TC-10", "Medicine", "Delete medicine with no linked historical sales", "Executes DELETE FROM medicines WHERE medicine_id = ?", "Record deleted; row removed from DOM", "PASS"],
        ["TC-11", "Supplier", "Add new wholesale supplier with valid contact info", "Inserts into suppliers table; appears in purchase dropdown", "Record saved; dropdown dynamically populated", "PASS"],
        ["TC-12", "Supplier", "Attempt delete of supplier with linked purchase orders", "Foreign key constraint blocks deletion; returns error", "Database constraint enforced; deletion safely blocked", "PASS"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[0.6, 0.8, 1.8, 1.8, 0.8, 0.5], font_size=7.5, hdr_font_size=8.5, top_margin=25, bottom_margin=25)

def build_page_56(doc):
    """PAGE 56: Comprehensive Test Cases & Execution Results (Part 2)"""
    h = doc.add_heading("9.7 COMPREHENSIVE TEST CASES & RESULTS (PART 2)", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(4)

    p1 = doc.add_paragraph(
        "Table 9.2 documents empirical test execution results for Purchases, POS Concurrency, Billing Invoices, and Expiry Radar."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(3)

    headers = ["Test ID", "Module", "Test Input / User Action", "Expected Result", "Actual Result", "Status"]
    rows = [
        ["TC-13", "Purchase", "Record consignment (Qty: 100, Price: 15.00)", "Inserts purchase & purchase_items; stock +100 units", "Stock increases by 100; total expense computed", "PASS"],
        ["TC-14", "Purchase", "Submit purchase with non-existent supplier ID", "Foreign key violation caught; transaction rolls back", "Transaction aborted; zero partial data committed", "PASS"],
        ["TC-15", "Sales POS", "Record sale of 5 units (Available Stock: 20)", "Inserts sale & sale_items; stock becomes 15; bill created", "Stock decremented to 15; bill generated with PAID", "PASS"],
        ["TC-16", "Sales POS", "Attempt sale of 50 units (Available Stock: 10)", "Fails stock check; transaction rolls back with HTTP 409", "Sale rejected: 'Not enough stock available'", "PASS"],
        ["TC-17", "Sales POS", "Simultaneous sale at two counters for last 5 units", "SELECT FOR UPDATE locks row; 1st succeeds, 2nd rejected", "Zero overselling; inventory balance strictly 0", "PASS"],
        ["TC-18", "Billing", "Inspect invoice generated automatically for sale", "Invoice details match customer name, date, and items", "Itemized receipt displayed with line subtotals", "PASS"],
        ["TC-19", "Billing", "Update invoice payment status from PENDING to PAID", "Executes UPDATE billings SET payment_status = 'PAID'", "Status badge updates to emerald 'PAID' immediately", "PASS"],
        ["TC-20", "Expiry", "Query medicines expiring in 15 days", "DATEDIFF returns 15; displays amber 'Expiring Soon' badge", "Medicine tagged with amber badge (15d remaining)", "PASS"],
        ["TC-21", "Expiry", "Query medicine with past expiry date (2025-01-01)", "DATEDIFF returns negative value; displays crimson badge", "Medicine tagged with crimson 'Expired' badge", "PASS"],
        ["TC-22", "Reports", "Generate monthly sales revenue report by date range", "Aggregates SUM(total_amount); returns records & totals", "Calculates gross revenue and volume accurately", "PASS"],
        ["TC-23", "Reports", "Generate inventory valuation report", "Calculates SUM(purchase_price * stock) across catalog", "Total inventory capital valuation displayed in card", "PASS"],
        ["TC-24", "Security", "Submit SQL injection (' OR '1'='1) in medicine search", "PreparedStatement treats string literally; no injection", "No unauthorized data exposed; literal search executed", "PASS"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[0.6, 0.8, 1.8, 1.8, 0.8, 0.5], font_size=7.5, hdr_font_size=8.5, top_margin=25, bottom_margin=25)

def build_page_57(doc):
    """PAGE 57: Known Limitations & Chapter 10: Future Enhancements"""
    h = doc.add_heading("10. FUTURE ENHANCEMENTS & SYSTEM LIMITATIONS", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    h2_1 = doc.add_heading("10.1 Known System Boundaries and Limitations", level=2)
    h2_1.paragraph_format.space_before = Pt(4)
    h2_1.paragraph_format.space_after = Pt(4)

    p1 = doc.add_paragraph(
        "While MedStock successfully fulfills all core operational requirements for a standalone pharmacy dispensary, several technical "
        "and architectural boundaries represent opportunities for future expansion:\n"
        "1. Single-Store Topology: MedStock currently operates within a single local database instance; enterprise multi-branch inventory synchronization across distributed geographic locations is not currently supported.\n"
        "2. Manual Optical Input: Medicine selection relies on keyboard typing and autocomplete search rather than automated laser barcode/QR-code scanning hardware integration.\n"
        "3. Manual Settlement Confirmation: Payment methods (Cash, Card, UPI) are recorded administratively; direct clearing via bank payment gateway APIs (e.g. Stripe, Razorpay) is not integrated."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2_2 = doc.add_heading("10.2 Roadmap for Future Technical Enhancements", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    headers = ["Enhancement Domain", "Proposed Advanced Capability", "Target Engineering Architecture"]
    rows = [
        ["Hardware Integration", "Handheld Barcode & GS1 DataMatrix Scanner Support", "USB/Bluetooth HID barcode listener populating medicine ID directly into sales cart."],
        ["Automated Procurement", "Predictive Re-order Triggers & Supplier EDI", "Automated email/API purchase order generation when stock falls below re-order points."],
        ["Patient Communication", "Digital SMS & WhatsApp Automated Invoicing", "Twilio / WhatsApp Business Cloud API integration dispatching PDF bills directly to customer phones."],
        ["Enterprise Scaling", "Multi-Branch Cloud Synchronization & Central ERP", "Migrating database persistence to AWS Aurora MySQL with read replicas and tenant isolation."],
        ["Clinical Compliance", "Drug Interaction & Dosage Warning Engine", "Clinical pharmacology database integration alerting cashiers to contraindicated drug combinations."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.5, 2.3])

def build_page_58(doc):
    """PAGE 58: Chapter 11: Conclusion & Academic Learning Outcomes"""
    h = doc.add_heading("11. CONCLUSION & ACADEMIC LEARNING OUTCOMES", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The design, development, and deployment of the “MedStock – Pharmacy Management System” represents a comprehensive practical "
        "application of core computer science disciplines acquired during the Master of Computer Applications (MCA) curriculum. "
        "The project successfully resolved the acute operational dilemmas of manual pharmacy administration—data entry errors, "
        "unmonitored drug obsolescence, inventory stock-outs, and concurrency overselling—by engineering a unified, high-performance web platform."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("11.1 Key Academic and Engineering Competencies Developed", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "Through the four progressive development phases, this project provided in-depth practical mastery across several technical domains:\n"
        "• Enterprise Java & Jakarta EE 10: Developed multi-threaded servlet controllers, implemented request interceptor firewalls (`AuthFilter`), and mastered the container lifecycle on Apache Tomcat 11.0.\n"
        "• Relational Database Engineering & ACID Transactions: Designed a normalized 3NF MySQL schema, implemented pessimistic row locking (`SELECT ... FOR UPDATE`), and enforced referential integrity across multi-table inventory operations.\n"
        "• Industrial-Strength Web Cryptography: Implemented salted PBKDF2 password hashing, eliminated session fixation vulnerabilities, and enforced HTTP browser cache elimination headers.\n"
        "• Asynchronous Full-Stack Web Architecture: Constructed a responsive clinical design system using semantic HTML5, CSS Grid tokens, and vanilla JavaScript Fetch API, achieving desktop-grade application responsiveness."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    p3 = doc.add_paragraph(
        "In conclusion, MedStock fulfills all practical objectives prescribed for the MCA practical course. The project demonstrates "
        "that modern web standards and disciplined software engineering practices can deliver robust, production-grade solutions for "
        "critical healthcare information management."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_59(doc):
    """PAGE 59: References & Academic Bibliography"""
    h = doc.add_heading("REFERENCES & ACADEMIC BIBLIOGRAPHY", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(12)

    p_lead = doc.add_paragraph(
        "The engineering design, architectural patterns, and security implementations of MedStock are grounded in established "
        "academic literature, standard specifications, and authoritative technical documentation:"
    )
    p_lead.paragraph_format.line_spacing = 1.15
    p_lead.paragraph_format.space_after = Pt(8)

    references = [
        ("1. Oracle Corporation (2026). ", "Java Platform, Standard Edition Documentation (JDK 26). Oracle Technology Network. https://docs.oracle.com/en/java/javase/"),
        ("2. Eclipse Foundation (2023). ", "Jakarta Servlet Specification, Version 6.0. Jakarta EE Standards Body. https://jakarta.ee/specifications/servlet/6.0/"),
        ("3. Apache Software Foundation (2025). ", "Apache Tomcat 11.0 Architecture & Configuration Guide. The Apache Software Foundation. https://tomcat.apache.org/tomcat-11.0-doc/"),
        ("4. Oracle Corporation (2025). ", "MySQL 8.0 Reference Manual: InnoDB Storage Engine & Transaction Model. Oracle Corporation. https://dev.mysql.com/doc/refman/8.0/en/"),
        ("5. OWASP Foundation (2021). ", "OWASP Top Ten Web Application Security Risks (2021). Open Web Application Security Project. https://owasp.org/Top10/"),
        ("6. World Health Organization (WHO) (2014). ", "Joint FIP/WHO Guidelines on Good Pharmacy Practice: Standards for Quality of Pharmacy Services. WHO Technical Report Series, No. 961."),
        ("7. Pressman, R. S., & Maxim, B. R. (2020). ", "Software Engineering: A Practitioner's Approach (9th ed.). McGraw-Hill Education."),
        ("8. Silberschatz, A., Korth, H. F., & Sudarshan, S. (2020). ", "Database System Concepts (7th ed.). McGraw-Hill Education."),
        ("9. Bloch, J. (2018). ", "Effective Java (3rd ed.). Addison-Wesley Professional."),
        ("10. Fielding, R. T. (2000). ", "Architectural Styles and the Design of Network-based Software Architectures. Doctoral Dissertation, University of California, Irvine."),
        ("11. National Institute of Standards and Technology (NIST) (2017). ", "Digital Identity Guidelines: Authentication and Lifecycle Management (Special Publication 800-63B). U.S. Department of Commerce."),
        ("12. Mozilla Developer Network (MDN) (2025). ", "Using the Fetch API & Modern JavaScript Standards. MDN Web Docs. https://developer.mozilla.org/"),
    ]

    for prefix, body in references:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_after = Pt(4)
        r1 = p.add_run(prefix)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(10)
        r1.font.bold = True
        r2 = p.add_run(body)
        r2.font.name = "Times New Roman"
        r2.font.size = Pt(10)

def build_page_60(doc):
    """PAGE 60: Appendices: Viva Voce Examination Guide & Checklist"""
    h = doc.add_heading("APPENDICES — VIVA VOCE EXAMINATION GUIDE & CHECKLIST", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("Appendix A: Key MCA Viva Voce Questions & Technical Answers", level=2)
    h2.paragraph_format.space_before = Pt(4)
    h2.paragraph_format.space_after = Pt(4)

    headers = ["Examiner Viva Question", "Concise Engineering Answer Grounded in MedStock"]
    rows = [
        ["Q1. Why use Servlets rather than legacy CGI scripts?", "Servlets run inside Tomcat's multi-threaded JVM process; each request allocates a lightweight thread rather than spawning a heavy OS process, delivering 100x higher throughput."],
        ["Q2. How does MedStock prevent concurrent overselling of drugs?", "SalesServlet executes `SELECT stock_quantity FROM medicines WHERE medicine_id = ? FOR UPDATE`, placing an exclusive InnoDB row lock that forces simultaneous counter sales to queue sequentially."],
        ["Q3. What is the role of AuthFilter in web security?", "AuthFilter intercepts all incoming HTTP requests via `@WebFilter(\"/*\")`. It verifies active session authentication tokens, redirects unauthenticated access to login, and injects cache-control headers."],
        ["Q4. Why use PBKDF2 instead of simple SHA-256 for passwords?", "Simple SHA-256 is vulnerable to GPU rainbow table cracking. PBKDF2 incorporates a 16-byte random salt and 10,000 hash iterations, making brute-force cracking computationally impractical."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[2.3, 4.0])

    h2_2 = doc.add_heading("Appendix B: Pre-Submission Project Verification Checklist", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p_check = doc.add_paragraph(
        "[X] All 8 Subsystems (Auth, Dashboard, Medicine, Supplier, Purchase, Sales, Billing, Expiry, Reports) verified operational.\n"
        "[X] Database schema and Phase 4 migration scripts deployed and verified on MySQL 8.0 InnoDB engine.\n"
        "[X] Cryptographic PBKDF2 password hashing with automatic plain-text upgrade verified functional.\n"
        "[X] Session fixation defense and browser cache-control headers tested and validated.\n"
        "[X] Report formatting adheres strictly to A4 page size, Times New Roman typography, and exact 60-page allocation."
    )
    p_check.paragraph_format.line_spacing = 1.15
    p_check.paragraph_format.space_after = Pt(4)
