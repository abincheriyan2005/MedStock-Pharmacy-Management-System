# pages_17_to_24.py - Chapter 6 (Workflow) and Chapter 7 Part 1 (Phase 1)
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from doc_helpers import (
    create_academic_table, create_callout_box, create_code_block,
    set_cell_background, set_cell_margins, set_cell_border
)

def build_page_17(doc):
    """PAGE 17: Chapter 6: Workflow of the Project — High-Level System Architecture"""
    h = doc.add_heading("6. WORKFLOW OF THE PROJECT — SYSTEM ARCHITECTURE", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "MedStock is engineered according to the classical Three-Tier Enterprise Architectural Pattern, comprising the Presentation Tier "
        "(Client Layer), Application Tier (Business Logic & Controller Layer), and Data Tier (Persistence Layer). This architectural "
        "decoupling ensures high modularity, strict separation of concerns, and ease of future enterprise scalability."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(6)

    h2 = doc.add_heading("6.1 Three-Tier Architectural Topology", level=2)
    h2.paragraph_format.space_before = Pt(4)
    h2.paragraph_format.space_after = Pt(4)

    arch_diagram = (
        "+-----------------------------------------------------------------------------------+\n"
        "|                             PRESENTATION TIER (CLIENT)                            |\n"
        "|   HTML5 Semantic Structure | CSS3 Style Tokens (style.css) | Vanilla JS Fetch API |\n"
        "|   Pages: login.html, dashboard.jsp, medicine.jsp, sales.jsp, billing.jsp, etc.    |\n"
        "+-----------------------------------------+-----------------------------------------+\n"
        "                                          |  HTTP / HTTPS Requests (JSON / Form Data)\n"
        "                                          v  HTTP 200 / 401 / 500 (JSON Payloads)\n"
        "+-----------------------------------------------------------------------------------+\n"
        "|                    APPLICATION TIER (APACHE TOMCAT 11.0 / JAKARTA EE)             |\n"
        "|  [Security Firewall: AuthFilter] ---> [Jakarta Servlets (Controllers)]            |\n"
        "|  * LoginServlet / LogoutServlet      * MedicineServlet / SupplierServlet          |\n"
        "|  * PurchaseServlet / SalesServlet    * BillingServlet / ExpiryServlet             |\n"
        "|  * ReportsServlet / DashboardServlet * PasswordUtil (Salted PBKDF2 Cryptography)   |\n"
        "+-----------------------------------------+-----------------------------------------+\n"
        "                                          |  JDBC Type 4 Driver Protocol (Port 3306)\n"
        "                                          v  PreparedStatement / ACID Transactions\n"
        "+-----------------------------------------------------------------------------------+\n"
        "|                            DATA TIER (MYSQL COMMUNITY 8.0/8.4)                    |\n"
        "|   Database: `medstock` | Storage Engine: InnoDB (Full ACID Support & Foreign Keys)|\n"
        "|   Tables: users, medicines, suppliers, purchases, purchase_items, sales,          |\n"
        "|           sale_items, billings | Indices: idx_medicine_name, idx_expiry_date      |\n"
        "+-----------------------------------------------------------------------------------+"
    )
    create_code_block(doc, arch_diagram, "Figure 6.1: High-Level Three-Tier System Architecture of MedStock")

    p2 = doc.add_paragraph(
        "Each architectural tier executes within its dedicated boundary. The presentation tier runs inside the end-user's browser "
        "sandbox, rendering HTML5 DOM trees and dispatching asynchronous HTTP requests. The application tier executes on Apache Tomcat, "
        "managing thread pools, session lifecycles, and cryptographic functions. The data tier operates as an isolated MySQL daemon, "
        "guaranteeing durable persistence on physical storage."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

def build_page_18(doc):
    """PAGE 18: User Authentication & Session Security Workflow"""
    h = doc.add_heading("6.2 User Authentication & Session Security Workflow", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Authentication in MedStock establishes the verified identity of administrative operators before granting access to sensitive "
        "pharmacy inventory and financial records. The authentication pipeline incorporates modern cryptographic defense mechanisms, "
        "including salted PBKDF2 password derivation, session fixation elimination, and automated legacy credential upgrades."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(6)

    h2 = doc.add_heading("6.2.1 Authentication Handshake Sequence", level=2)
    h2.paragraph_format.space_before = Pt(4)
    h2.paragraph_format.space_after = Pt(4)

    auth_diagram = (
        "Client Browser             AuthFilter           LoginServlet        PasswordUtil         MySQL Database\n"
        "      |                         |                     |                   |                     |\n"
        "  1.  |-- POST /login (form) -->|                     |                   |                     |\n"
        "  2.  |                         |-- Pass (Public) --->|                   |                     |\n"
        "  3.  |                         |                     |-- Query user by username -------------->|\n"
        "  4.  |                         |                     |<-- Returns user_id, hash, role ---------|\n"
        "  5.  |                         |                     |-- verifyPassword(password, hash) ------>|\n"
        "  6.  |                         |                     |<-- PBKDF2 Valid (True / False) ---------|\n"
        "  7.  |                         |                     |-- [If Legacy Text] Auto-upgrade Hash -->|\n"
        "  8.  |                         |                     |-- Invalidate old session (Anti-Fixation)|\n"
        "  9.  |                         |                     |-- Create new HttpSession (userId, role) |\n"
        " 10.  |<-- 302 Redirect to /dashboard.jsp ------------|                   |                     |\n"
        " 11.  |-- GET /dashboard.jsp -->|                     |                   |                     |\n"
        " 12.  |                         |-- Session Valid? -->| (Allows request to render dashboard)    |"
    )
    create_code_block(doc, auth_diagram, "Figure 6.2: Authentication & Session Handshake Sequence Diagram")

    p2 = doc.add_paragraph(
        "A critical security milestone implemented in `LoginServlet` is defense against Session Fixation attacks. When valid credentials "
        "are authenticated, any pre-existing session token associated with the unauthenticated login form is forcibly invalidated via "
        "`oldSession.invalidate()`. A pristine session object is then instantiated (`request.getSession(true)`), and authenticated attributes "
        "(`userId`, `username`, `role`) are bound to it. Subsequent navigation through the application is governed by `AuthFilter`, which "
        "inspects every incoming URI and redirects unauthenticated requests to `/login.html?error=SessionExpired`."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

def build_page_19(doc):
    """PAGE 19: Request-Response Lifecycle & Controller Dispatch"""
    h = doc.add_heading("6.3 Request-Response Lifecycle & Controller Dispatch", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Communication between the frontend user interface and backend Java servlets follows a standardized asynchronous Request-Response "
        "Lifecycle. MedStock utilizes the Fetch API in vanilla JavaScript to transmit and receive asynchronous JSON payloads, providing a "
        "smooth, desktop-like single-page application (SPA) user experience without disruptive full-page browser reloads."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(6)

    h2 = doc.add_heading("6.3.1 Detailed Step-by-Step Request Lifecycle", level=2)
    h2.paragraph_format.space_before = Pt(4)
    h2.paragraph_format.space_after = Pt(4)

    headers = ["Lifecycle Stage", "Action Performed by Architecture", "Technical Mechanism / Code Location"]
    rows = [
        ["1. Event Trigger", "User interacts with UI (e.g., clicking Add Medicine or searching a drug name)", "DOM Event Listener invokes asynchronous JavaScript function in module script"],
        ["2. Client Dispatch", "Browser constructs HTTP GET or POST request with URL parameters or form data", "fetch('medicine', { method: 'POST', body: formData }) with UTF-8 encoding"],
        ["3. Filter Gate", "AuthFilter intercepts incoming request and verifies active HttpSession attributes", "AuthFilter.doFilter(): verifies session.getAttribute('username') != null"],
        ["4. Servlet Routing", "Tomcat matches URI path with @WebServlet annotations and allocates worker thread", "Tomcat thread pool invokes MedicineServlet.doGet() or doPost()"],
        ["5. DB Execution", "Servlet borrows JDBC connection, binds parameters, and executes SQL query", "try (Connection con = DatabaseConnection.getConnection(); PreparedStatement ps = ...)"],
        ["6. JSON Response", "Servlet serializes ResultSet to JSON and sets Content-Type and Cache-Control headers", "response.setContentType('application/json'); out.write(jsonString)"],
        ["7. DOM Update", "Client-side promise resolves, parses JSON payload, and dynamically renders table", "res.json().then(data => renderTable(data)): updates table tbody innerHTML"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.5, 2.3])

    p2 = doc.add_paragraph(
        "To ensure robust client-side session error handling, all API requests route through a centralized helper function `apiRequest()` "
        "defined in `js/script.js`. If an HTTP 401 Unauthorized status is returned by `AuthFilter` (indicating session expiration during an "
        "AJAX call), the helper automatically redirects the browser window to `login.html?error=SessionExpired`, preventing cryptic JavaScript parsing failures."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

def build_page_20(doc):
    """PAGE 20: Transactional Inventory & Purchase/Sales Workflow"""
    h = doc.add_heading("6.4 Transactional Inventory & Concurrency Workflow", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "In pharmaceutical retail, inventory integrity is paramount. Multi-counter operations frequently experience concurrency race "
        "conditions where multiple sales counters attempt to dispense the same physical stock simultaneously. MedStock implements strict "
        "ACID transactional boundaries and pessimistic database row locking to guarantee zero inventory discrepancies."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(6)

    h2 = doc.add_heading("6.4.1 ACID Transaction Execution Sequence in SalesServlet", level=2)
    h2.paragraph_format.space_before = Pt(4)
    h2.paragraph_format.space_after = Pt(4)

    txn_diagram = (
        "  Start Transaction: con.setAutoCommit(false)\n"
        "         |\n"
        "         v\n"
        "  [Step 1: Pessimistic Row Lock]\n"
        "  SELECT medicine_name, stock_quantity FROM medicines WHERE medicine_id = ? FOR UPDATE\n"
        "         |\n"
        "         +---> Stock < Requested Quantity? ---> YES: con.rollback() -> HTTP 409 Conflict\n"
        "         |\n"
        "        NO\n"
        "         v\n"
        "  [Step 2: Insert Sale Master Record]\n"
        "  INSERT INTO sales (customer_name, sale_date, total_amount) VALUES (?, ?, ?)\n"
        "  ===> Retrieve generated sale_id via ps.getGeneratedKeys()\n"
        "         |\n"
        "         v\n"
        "  [Step 3: Insert Line Item Record]\n"
        "  INSERT INTO sale_items (sale_id, medicine_id, quantity, unit_price, subtotal) VALUES (?, ?, ?, ?, ?)\n"
        "         |\n"
        "         v\n"
        "  [Step 4: Atomic Inventory Decrement]\n"
        "  UPDATE medicines SET stock_quantity = stock_quantity - ? WHERE medicine_id = ? AND stock_quantity >= ?\n"
        "         |\n"
        "         v\n"
        "  [Step 5: Automatic Billing Generation]\n"
        "  INSERT INTO billings (sale_id, bill_date, payment_method, amount, payment_status) VALUES (?, ?, ?, ?, 'PAID')\n"
        "         |\n"
        "         +---> SQL Exception Encountered? ---> YES: con.rollback() -> HTTP 500 Error\n"
        "         |\n"
        "        NO\n"
        "         v\n"
        "  Commit Transaction: con.commit() ===> Success HTTP 200 JSON Response (Includes Invoice ID)"
    )
    create_code_block(doc, txn_diagram, "Figure 6.3: Multi-Table Transaction & Row Locking Workflow in SalesServlet")

    p2 = doc.add_paragraph(
        "By chaining `SELECT ... FOR UPDATE` with `UPDATE ... WHERE stock_quantity >= ?`, MedStock prevents phantom reads and "
        "race-condition over-selling. If two cashiers attempt to sell the last 5 strips of Amoxicillin at the exact same millisecond, "
        "the database engine places an exclusive lock on the medicine row. The first transaction succeeds and decrements stock to 0; "
        "the second transaction is released from lock, detects zero remaining stock, triggers a rollback, and returns a clean error message to the second cashier."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

def build_page_21(doc):
    """PAGE 21: Relational Data Flow & Expiry Evaluation Workflow"""
    h = doc.add_heading("6.5 Relational Data Flow & Expiry Evaluation Workflow", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Data flow analysis traces the movement of information across system entities, processing servlets, and persistent database tables. "
        "MedStock integrates inventory changes, procurement invoices, sales receipts, and automated expiration monitoring into a synchronized pipeline."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(6)

    h2 = doc.add_heading("6.5.1 Expiry Surveillance Mathematical Logic", level=2)
    h2.paragraph_format.space_before = Pt(4)
    h2.paragraph_format.space_after = Pt(4)

    p2 = doc.add_paragraph(
        "MedStock monitors drug lifecycles using database-calculated date differentials via MySQL's `DATEDIFF(expiry_date, CURDATE())` "
        "function. This avoids client-side time-zone discrepancies and guarantees continuous mathematical precision:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Evaluation Condition", "Mathematical Formula", "Calculated Status", "Visual UI Badge & Action Triggered"]
    rows = [
        ["Past Expiration Date", "DATEDIFF(expiry_date, CURDATE()) < 0", "Expired", "Red Badge ('expired'). Quarantine immediately; block from POS sales terminal."],
        ["Critical Expiration Window", "0 <= DATEDIFF(expiry_date, CURDATE()) <= 30", "Expiring Soon", "Amber Badge ('low'). Display in dashboard alert feed; prioritize dispensing or return to vendor."],
        ["Adequate Shelf Life", "DATEDIFF(expiry_date, CURDATE()) > 30", "Valid", "Green Badge ('available'). Standard stock; unrestricted dispensation."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.2, 1.2, 1.4])

    h2_2 = doc.add_heading("6.5.2 Data Flow Diagram (DFD Level 1) Overview", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p3 = doc.add_paragraph(
        "In the Level 1 DFD, primary external entities (Pharmacist, Supplier, and Customer) interact with core sub-processes: "
        "Process 1.0 (Authenticate User) validates credentials against `users`; Process 2.0 (Manage Inventory) updates `medicines`; "
        "Process 3.0 (Process Inbound Consignments) records vendor data in `suppliers`, `purchases`, and `purchase_items`; "
        "Process 4.0 (Process Outbound POS Dispensation) creates records in `sales` and `sale_items`; Process 5.0 (Generate Billing Invoices) "
        "populates `billings`; and Process 6.0 (Compute Expiry & Financial Reports) queries aggregate views for dashboard analytics."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_22(doc):
    """PAGE 22: Chapter 7: Modules of the Project — Development Methodology"""
    h = doc.add_heading("7. MODULES OF THE PROJECT — METHODOLOGY OVERVIEW", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The architecture and functional implementation of MedStock was realized through an iterative, four-phase software "
        "engineering lifecycle. Rather than adopting a rigid linear waterfall approach, the project followed an agile, progressive "
        "refinement methodology where each phase established a concrete, testable technological foundation for subsequent development."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.0 Phase-Wise Development Lifecycle Overview", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    headers = ["Development Phase", "Core Technical Focus & Academic Scope", "Key Milestones & Concrete Deliverables"]
    rows = [
        ["Phase 1: Project Foundation", "Domain analysis, problem formulation, stakeholder modeling, and authentication concept", "System requirement specifications, functional blueprints, initial login wireframe concepts"],
        ["Phase 2: Java OOP Structure", "Object-Oriented Programming foundations, modular packages, interface abstraction, custom exceptions", "Package architecture (model, service, operations, exception), User entity, UserOperations contract, InvalidInputException"],
        ["Phase 3: Frontend Development", "Responsive web UI engineering, CSS design system tokens, client-side validation, dashboard layout", "login.html, dashboard.jsp, 8 module view templates, CSS grid layout engine, modal dialog forms"],
        ["Phase 4: Backend & DB Integration", "Jakarta EE 10 servlets, Type 4 JDBC persistence, MySQL schema migrations, PBKDF2 cryptography", "10 production servlets, AuthFilter firewall, DatabaseConnection factory, multi-table ACID transactions, billing automation"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.5, 2.3])

    p2 = doc.add_paragraph(
        "This four-phase progression guaranteed that software architectural decisions made in early conceptual stages directly "
        "informed backend database design and frontend user interface implementation. The following sections provide an exhaustive, "
        "phase-by-phase and module-by-module documentation of design, structural code, and operational execution."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

def build_page_23(doc):
    """PAGE 23: Phase 1: Project Foundation & Domain Modeling"""
    h = doc.add_heading("7.1 PHASE 1 — PROJECT FOUNDATION & DOMAIN MODELING", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Phase 1 established the conceptual and structural foundation for MedStock. The initial weeks of the project were dedicated "
        "to detailed domain research into retail pharmacy operations, eliciting requirements from practicing community chemists, and "
        "devising an architectural blueprint capable of addressing clinical compliance requirements."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.1.1 Problem Discovery and Stakeholder Requirements", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "Through operational interviews and workflow shadowing in community dispensaries, several key functional requirements "
        "were identified as critical for Phase 1 baseline design:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    p_reqs = doc.add_paragraph(
        "• Unification of Stock Records: Pharmacists required a single digital catalog where drugs could be searched instantly by commercial brand name, generic category, or batch number.\n"
        "• Point-of-Sale Speed: Dispensing chemists emphasized that sales recording must not exceed 5 seconds per transaction to avoid counter queues during morning and evening rush hours.\n"
        "• Supplier Accountability: Procurement staff needed structured vendor contact profiles directly linked to inbound purchase consignments.\n"
        "• Zero-Installation Client Access: Store owners specified that staff computers, counter tablets, and back-office laptops must access the system via standard web browsers without installing native client runtime software."
    )
    p_reqs.paragraph_format.line_spacing = 1.15
    p_reqs.paragraph_format.space_after = Pt(8)

    h2_2 = doc.add_heading("7.1.2 Initial System Blueprint and Domain Boundaries", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(6)

    p3 = doc.add_paragraph(
        "Based on these findings, Phase 1 established the foundational project boundaries. The system was defined as a web application "
        "hosted locally on Apache Tomcat, backed by a relational database, and organized into 8 distinct operational subsystems: "
        "Authentication, Dashboard, Medicine Catalog, Supplier Directory, Purchase Orders, POS Sales, Automated Billing, and Expiration Surveillance."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_24(doc):
    """PAGE 24: Phase 1: Authentication Concept & Initial Prototyping"""
    h = doc.add_heading("7.1.3 Phase 1 — Authentication Concept & Initial Prototyping", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "A primary focus of Phase 1 was designing the administrative gateway. In pharmaceutical management, unauthenticated access "
        "must be strictly prohibited: unauthorized individuals must never be permitted to inspect prescription histories, alter medication "
        "prices, or tamper with stock quantities. Consequently, the user login concept was prioritized as the initial entry point."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.1.4 Initial Authentication Model and Navigation Wireframe", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "During Phase 1, the preliminary authentication flow was modeled conceptually as a single-entry gate. Users provide their unique "
        "username and secret password via a clean web form. Upon successful credential verification, the system instantiates an authenticated "
        "session context and navigates the user to a centralized executive dashboard."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(6)

    proto_diagram = (
        "+-----------------------------------------------------------------------------------+\n"
        "|                        PHASE 1 CONCEPTUAL NAVIGATION WIREFRAME                     |\n"
        "+-----------------------------------------------------------------------------------+\n"
        "|  [Public Entry]                                                                   |\n"
        "|  http://localhost:8080/MedStock/login.html                                        |\n"
        "|  +-----------------------------------------------------------------------------+  |\n"
        "|  |                         MEDSTOCK - PHARMACY SYSTEM                          |  |\n"
        "|  |    Username: [ admin               ]                                        |  |\n"
        "|  |    Password: [ **********          ]                                        |  |\n"
        "|  |    [ SUBMIT / LOGIN BUTTON         ]                                        |  |\n"
        "|  +-----------------------------------------------------------------------------+  |\n"
        "|                                       | (Upon Successful Verification)            |\n"
        "|                                       v                                           |\n"
        "|  [Protected Administrative Console] -> /dashboard.jsp                             |\n"
        "|  +-----------------------------------------------------------------------------+  |\n"
        "|  | Top Bar: Logged in as: admin | Role: ADMIN | [LOGOUT LINK]                  |  |\n"
        "|  | Sidebar: [Dashboard] [Medicines] [Suppliers] [Purchases] [Sales] [Reports]  |  |\n"
        "|  | Main View: Key Inventory Statistics & Summary Data Feeds                    |  |\n"
        "|  +-----------------------------------------------------------------------------+  |\n"
        "+-----------------------------------------------------------------------------------+"
    )
    create_code_block(doc, proto_diagram, "Figure 7.1: Phase 1 Conceptual Authentication and Dashboard Wireframe")

    p3 = doc.add_paragraph(
        "This conceptual wireframe established the foundational layout contract that was preserved throughout all subsequent development "
        "phases. The sidebar navigation, top administrative status bar, and centralized view container became the uniform standard "
        "for the entire MedStock web application."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)
