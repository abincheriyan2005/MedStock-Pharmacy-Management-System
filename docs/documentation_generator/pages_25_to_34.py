# pages_25_to_34.py - Chapter 7 Part 2 (Phase 2 Java OOP and Phase 3 Frontend)
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from doc_helpers import (
    create_academic_table, create_callout_box, create_code_block,
    set_cell_background, set_cell_margins, set_cell_border
)

def build_page_25(doc):
    """PAGE 25: Phase 2: Java Programming Structure & OOP Foundations"""
    h = doc.add_heading("7.2 PHASE 2 — JAVA OOP STRUCTURAL FOUNDATIONS", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "In Phase 2, the MedStock codebase was structured around foundational Object-Oriented Programming (OOP) principles in Java. "
        "A critical academic requirement of the MCA curriculum is demonstrating practical mastery of core OOP paradigms: "
        "Encapsulation, Inheritance, Polymorphism, and Abstraction. Phase 2 translated these theoretical concepts into concrete, "
        "reusable Java classes that govern user operations and domain modeling."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.2.1 Object-Oriented Paradigms in MedStock", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    headers = ["OOP Paradigm", "Theoretical Computer Science Concept", "Concrete Implementation in MedStock"]
    rows = [
        ["Encapsulation", "Hiding internal object state and requiring all interaction through public accessors/mutators", "The User model class encapsulates private fields (userId, username, password, role) with strict public getters/setters."],
        ["Abstraction", "Separating essential interface contracts from complex background implementation mechanics", "The UserOperations interface defines abstract operation contracts (validate, authenticate) without exposing SQL or hashing."],
        ["Inheritance", "Deriving specialized behaviors and attributes from established base classes", "Custom InvalidInputException inherits from java.lang.Exception; all Servlets inherit from HttpServlet and GenericServlet."],
        ["Polymorphism", "Enabling objects of different concrete classes to respond dynamically to uniform method calls", "UserService implements UserOperations, allowing runtime injection and polymorphic substitution in controller servlets."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.5, 2.3])

    p2 = doc.add_paragraph(
        "By enforcing strict object-oriented separation, Phase 2 established a clean programming architecture. Classes are decoupled, "
        "responsibilities are strictly delineated, and domain business rules are isolated from database input/output logic."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

def build_page_26(doc):
    """PAGE 26: Phase 2: Package Architecture & Modular Organization"""
    h = doc.add_heading("7.2.2 Phase 2 — Package Architecture & Organization", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "A hallmark of professional software engineering is modular package organization. Instead of placing all Java source files "
        "into a single monolithic default package—which introduces tight coupling, namespace pollution, and maintenance hazards—Phase 2 "
        "partitioned the MedStock Java classes into logically cohesive, specialized packages."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.2.3 Package Decomposition Matrix", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    pkg_tree = (
        "src/ (or webapps/MedStock/WEB-INF/classes/)\n"
        " ├── model/\n"
        " │    └── User.java                    <-- Encapsulated domain entity for administrative users\n"
        " ├── operations/\n"
        " │    └── UserOperations.java          <-- Abstract interface defining operational user contracts\n"
        " ├── service/\n"
        " │    └── UserService.java             <-- Concrete service implementing validation & authentication\n"
        " ├── exception/\n"
        " │    └── InvalidInputException.java   <-- Custom checked exception for input gating\n"
        " └── servlet/\n"
        "      ├── DatabaseConnection.java      <-- JDBC connection manager & configuration loader\n"
        "      ├── PasswordUtil.java            <-- PBKDF2WithHmacSHA256 cryptography engine\n"
        "      ├── AuthFilter.java              <-- Centralized security interceptor & route guard\n"
        "      └── *Servlet.java (10 Servlets)  <-- HTTP controller endpoints for web operations"
    )
    create_code_block(doc, pkg_tree, "Figure 7.2: MedStock Package Hierarchy and Component Organization")

    p2 = doc.add_paragraph(
        "This package architecture achieves High Cohesion and Low Coupling: the `model` package is entirely independent of database "
        "libraries; the `operations` package contains pure interface contracts; the `service` package implements core business logic; "
        "the `exception` package provides system-wide error definitions; and the `servlet` package handles Jakarta EE HTTP transport. "
        "This separation guarantees that changes to web controllers do not destabilize the underlying domain model."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

def build_page_27(doc):
    """PAGE 27: Phase 2: Interface Design & Abstraction"""
    h = doc.add_heading("7.2.4 Phase 2 — Interface Design & Abstraction", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "In Java programming, an interface represents a pure contractual specification that defines what operations a component must "
        "support without prescribing how those operations are internally realized. In Phase 2, the `UserOperations` interface was designed "
        "to define all administrative user management functions, decoupled from any specific persistence mechanism."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.2.5 The UserOperations Contract and UserService Implementation", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "The `UserOperations` interface establishes the contract for credential verification, input validation, and user profile management:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    interface_code = (
        "package operations;\n"
        "import model.User;\n"
        "import exception.InvalidInputException;\n\n"
        "public interface UserOperations {\n"
        "    // Contractual method to validate user input fields\n"
        "    boolean validateInputs(String username, String password) throws InvalidInputException;\n\n"
        "    // Contractual method to authenticate user credentials\n"
        "    User authenticate(String username, String password) throws InvalidInputException;\n\n"
        "    // Contractual method to update user security profile\n"
        "    boolean updatePassword(int userId, String newPassword) throws InvalidInputException;\n"
        "}"
    )
    create_code_block(doc, interface_code, "Listing 7.1: The UserOperations Interface (operations/UserOperations.java)")

    p3 = doc.add_paragraph(
        "The concrete class `UserService` residing in package `service` implements `UserOperations`. By programming to the interface "
        "rather than the concrete implementation, MedStock adheres to the Dependency Inversion Principle (DIP) of SOLID software design. "
        "In future enhancements, alternative implementations (such as LDAP directory services or OAuth2 providers) can be substituted "
        "seamlessly without altering controller servlets."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_28(doc):
    """PAGE 28: Phase 2: Robust Exception Handling Architecture"""
    h = doc.add_heading("7.2.6 Phase 2 — Custom Exception Handling Architecture", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Robust error management is vital for enterprise applications. Unhandled exceptions result in server crashes, exposed stack "
        "traces, and negative user experiences. Phase 2 engineered a structured exception handling hierarchy centered around the custom "
        "checked exception `InvalidInputException`."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.2.7 Design and Implementation of InvalidInputException", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    exception_code = (
        "package exception;\n\n"
        "/**\n"
        " * Custom checked exception thrown when input validation fails in MedStock.\n"
        " * Encapsulates specific field error messages for user-friendly presentation.\n"
        " */\n"
        "public class InvalidInputException extends Exception {\n"
        "    private static final long serialVersionUID = 1L;\n"
        "    private String errorField;\n\n"
        "    public InvalidInputException(String message) {\n"
        "        super(message);\n"
        "    }\n\n"
        "    public InvalidInputException(String field, String message) {\n"
        "        super(message);\n"
        "        this.errorField = field;\n"
        "    }\n\n"
        "    public String getErrorField() {\n"
        "        return errorField;\n"
        "    }\n"
        "}"
    )
    create_code_block(doc, exception_code, "Listing 7.2: Custom Exception Definition (exception/InvalidInputException.java)")

    p2 = doc.add_paragraph(
        "By subclassing `java.lang.Exception`, `InvalidInputException` is a checked exception: the Java compiler mandates that any method "
        "invoking input validation must explicitly handle or declare the exception using `try-catch` blocks or `throws` clauses. "
        "In `UserService`, if a user submits an empty username, whitespace-only password, or out-of-range numeric stock value, the service "
        "instantiates and throws `InvalidInputException(\"username\", \"Username cannot be blank\")`. Controller servlets catch this specific "
        "exception, suppress technical stack traces, and translate the error into user-friendly JSON payloads or query-string alerts."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

def build_page_29(doc):
    """PAGE 29: Phase 3: Frontend Development & UI Design System"""
    h = doc.add_heading("7.3 PHASE 3 — FRONTEND ARCHITECTURE & DESIGN SYSTEM", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Phase 3 transitioned the MedStock project from Java structural foundations to an interactive, responsive web user interface. "
        "A core design priority was creating a visually compelling, professional clinical aesthetic that eliminates visual clutter, "
        "reduces cognitive fatigue for busy dispensary staff, and provides instant visual feedback for all transactional operations."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.3.1 Centralized CSS Design Tokens in style.css", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "The frontend design system is centralized within `css/style.css` (12,595 bytes). The design language utilizes CSS custom properties "
        "to define a cohesive, clinical color palette, modern typography, card elevations, and responsive spacing tokens:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Design Token / Variable", "Hex / CSS Value", "Visual Purpose in MedStock User Interface"]
    rows = [
        ["--primary-brand", "#35247d (Deep Indigo)", "Primary header branding, sidebar accent, major call-to-action buttons"],
        ["--secondary-accent", "#4f46e5 (Royal Purple)", "Interactive hover states, active navigation tabs, focused input highlights"],
        ["--bg-canvas", "#f7f6ff (Soft Lavender Gray)", "Main background canvas, reducing eye glare during extended work shifts"],
        ["--surface-card", "#ffffff (Pure White)", "Card containers, data tables, modal dialogs, elevated with 8px box-shadows"],
        ["--status-danger", "#dc2626 / #fee2e2 (Crimson)", "Expired medicine badges, delete confirmation buttons, critical low stock alerts"],
        ["--status-warning", "#b56a00 / #fff0cf (Amber)", "Expiring soon warning badges (within 30 days), pending payment status"],
        ["--status-success", "#16a34a / #dcfce7 (Emerald)", "Valid medicine badges, successful save notifications, paid invoice status"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.6, 1.8, 2.9])

    p3 = doc.add_paragraph(
        "By enforcing these design tokens consistently across all 8 module interfaces, MedStock provides visual predictability: "
        "users immediately recognize emerald as safe stock, amber as expiring inventory, and crimson as urgent clinical hazards."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_30(doc):
    """PAGE 30: Phase 3: Login Interface Implementation (login.html)"""
    h = doc.add_heading("7.3.2 Phase 3 — Authentication & Login Interface", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The public entryway to the application is implemented in `login.html` (4,029 bytes). Designed with an uncluttered, modern "
        "card layout, the login view incorporates thoughtful user experience features including autofocus, autocomplete attributes, "
        "subtle elevation shadows, and dynamic URL query-string parameter parsing for error messaging."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.3.3 Structural Markup & Dynamic Alert Scripting", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "The login form submits via HTTP POST directly to the `@WebServlet(\"/login\")` endpoint. To provide seamless feedback without "
        "server-side templating complexity, client-side JavaScript parses URL parameters passed back upon redirection:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    login_script_excerpt = (
        "// Dynamic query string handler in login.html\n"
        "const params = new URLSearchParams(window.location.search);\n"
        "const error = params.get('error');\n"
        "const isLogout = params.get('logout');\n"
        "const alertBox = document.getElementById('loginAlert');\n\n"
        "if (error) {\n"
        "    alertBox.className = 'alert-box alert-danger';\n"
        "    if (error === 'InvalidCredentials') alertBox.textContent = 'Invalid username or password. Please try again.';\n"
        "    else if (error === 'UsernameRequired') alertBox.textContent = 'Username cannot be empty.';\n"
        "    else if (error === 'PasswordRequired') alertBox.textContent = 'Password cannot be empty.';\n"
        "    else if (error === 'DatabaseError') alertBox.textContent = 'Database connection error. Verify MySQL is running.';\n"
        "    else if (error === 'SessionExpired') alertBox.textContent = 'Your session has expired. Please sign in.';\n"
        "    alertBox.style.display = 'block';\n"
        "} else if (isLogout === 'true') {\n"
        "    alertBox.className = 'alert-box alert-success';\n"
        "    alertBox.textContent = 'You have been logged out successfully.';\n"
        "    alertBox.style.display = 'block';\n"
        "}"
    )
    create_code_block(doc, login_script_excerpt, "Listing 7.3: Dynamic Error & Logout Notification Script in login.html")

    p3 = doc.add_paragraph(
        "This dynamic script ensures that when `LoginServlet` or `AuthFilter` redirects a user back to the login page, the user receives "
        "a specific, human-readable error banner rather than a generic HTTP error code, substantially enhancing application usability."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_31(doc):
    """PAGE 31: Phase 3: Dashboard Layout & Information Architecture"""
    h = doc.add_heading("7.3.4 Phase 3 — Executive Dashboard Layout (dashboard.jsp)", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Upon successful authentication, users are redirected to `dashboard.jsp` (12,796 bytes), the central operational command console "
        "of MedStock. The dashboard provides an immediate, 360-degree executive overview of pharmacy operational health, summarizing "
        "critical inventory KPIs, recent sales transactions, low-stock warnings, and impending drug expirations."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.3.5 Information Architecture and Key Metric Cards", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "The dashboard interface is structured into three primary visual zones: Top Navigation Bar, Summary Metric Cards, and Real-Time Feeds:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Dashboard Component", "Information Displayed", "Data Source & Computation"]
    rows = [
        ["Top Status Bar", "Active user greeting ('Logged in as: admin'), Role badge ('ADMIN'), and secure Logout button", "HttpSession attributes (username, role) verified in server-side scriptlet"],
        ["Total Medicines Card", "Count of distinct pharmaceutical drug SKUs registered in the dispensary catalog", "SELECT COUNT(*) FROM medicines (Queried via /dashboard-data endpoint)"],
        ["Total Stock Units Card", "Sum total of physical pharmaceutical units/tablets available across all catalog items", "SELECT SUM(stock_quantity) FROM medicines"],
        ["Active Suppliers Card", "Total number of verified wholesale pharmaceutical distributors on record", "SELECT COUNT(*) FROM suppliers"],
        ["Low Stock Alert Card", "Count of critical medications whose available stock is less than or equal to 10 units", "SELECT COUNT(*) FROM medicines WHERE stock_quantity <= 10"],
        ["Total Revenue Card", "Cumulative gross financial revenue earned across all completed sales transactions", "SELECT SUM(total_amount) FROM sales"],
        ["Recent Sales Feed", "Chronological list of the 5 most recent sales transactions with customer names and totals", "SELECT * FROM sales ORDER BY sale_id DESC LIMIT 5"],
        ["Expiry Radar Feed", "Immediate visual list of drugs expiring within the upcoming 30-day window", "SELECT * FROM medicines WHERE expiry_date <= DATE_ADD(CURDATE(), INTERVAL 30 DAY)"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.5, 2.3])

    p3 = doc.add_paragraph(
        "The dashboard fetches these metrics asynchronously from `@WebServlet(\"/dashboard-data\")` via Fetch API on page load, "
        "ensuring instant initial page rendering while complex statistical aggregations populate smoothly in the background."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_32(doc):
    """PAGE 32: Phase 3: Medicine & Supplier Management Interfaces"""
    h = doc.add_heading("7.3.6 Phase 3 — Medicine & Supplier Interfaces", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The core inventory master records of MedStock are managed through two dedicated interfaces: `medicine.jsp` (16,213 bytes) "
        "and `supplier.jsp` (13,177 bytes). Both interfaces adopt a responsive dual-layout pattern comprising a searchable data table "
        "and an interactive modal dialog form for creating and updating records."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.3.7 Medicine Catalog Interface (medicine.jsp)", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "The Medicine Management view renders a complete catalog of pharmaceutical items. Key user interactions include:\n"
        "• Real-Time Search Filter: A responsive search bar dynamically filters table rows as the user types, querying `@WebServlet(\"/medicine?search=...\")` across medicine name, category, and batch number.\n"
        "• Add/Edit Modal Dialog: A clean modal dialog enables staff to enter brand name, category (e.g. Antibiotic, Analgesic), batch number, manufacturer, purchase price, selling price, initial quantity, and expiry date.\n"
        "• Action Controls: Each table row features Edit and Delete buttons that trigger client-side pre-population and modal activation."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    h2_2 = doc.add_heading("7.3.8 Supplier Directory Interface (supplier.jsp)", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(6)

    p3 = doc.add_paragraph(
        "The Supplier Management view governs wholesale vendor relationships. Staff maintain detailed vendor directories including "
        "supplier corporate name, contact phone number, official email, and warehouse physical address. When adding purchase consignments, "
        "the supplier dropdown dynamically pulls verified vendors from this module, ensuring foreign key referential integrity."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_33(doc):
    """PAGE 33: Phase 3: Transactional Interfaces — Purchase, Sales & Billing UI"""
    h = doc.add_heading("7.3.9 Phase 3 — Transactional Interfaces: POS & Billing", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The transactional operational heart of MedStock consists of three closely synchronized interfaces: `purchase.jsp` (13,515 bytes), "
        "`sales.jsp` (18,965 bytes), and `billing.jsp` (14,066 bytes). These views coordinate the financial and physical movement of inventory."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.3.10 Purchase Management UI (purchase.jsp)", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "The Purchase Order interface enables staff to record inbound wholesale shipments. On modal open, the interface requests "
        "`/purchase?action=form_data`, dynamically populating verified supplier and medicine dropdowns. As the user adjusts purchase quantity "
        "or unit price, client-side JavaScript calculates the subtotal in real-time, preventing arithmetic discrepancies before submission."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    h2_2 = doc.add_heading("7.3.11 Point-of-Sale (POS) & Billing UI (sales.jsp & billing.jsp)", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(6)

    p3 = doc.add_paragraph(
        "The POS Sales terminal is optimized for high-speed dispensing. Staff enter customer name, select prescribed medicine, and input "
        "quantity. The interface visually displays current available stock: if requested quantity exceeds inventory, submission is gated "
        "immediately. Upon sale completion, the backend automatically generates a linked invoice record in `billing.jsp`."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

    headers = ["Transactional UI Feature", "Interface Location", "User Interaction & Operational Result"]
    rows = [
        ["Real-Time Subtotal Calculation", "purchase.jsp & sales.jsp", "JavaScript updates subtotal live on input: total = quantity * price"],
        ["Payment Method Selector", "sales.jsp & billing.jsp", "Radio/select options for Cash, Card, UPI; updates payment status"],
        ["Itemized Invoice Modal", "billing.jsp", "Fetches bill details & line items; provides printable receipt view for patients"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.8, 1.8, 2.7])

def build_page_34(doc):
    """PAGE 34: Phase 3: Expiry Tracking & Reporting Interfaces"""
    h = doc.add_heading("7.3.12 Phase 3 — Expiry Tracking & Reporting Interfaces", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The clinical safety and financial audit capabilities of MedStock are delivered through `expiry.jsp` (8,223 bytes) and "
        "`reports.jsp` (24,052 bytes). These interfaces transform raw relational database records into actionable clinical alerts "
        "and executive financial intelligence."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.3.13 Expiry Radar UI (expiry.jsp)", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "The Expiry Tracking view acts as an automated pharmaceutical safety radar. The interface provides instant filter buttons "
        "(All Medicines, Expired, Expiring Soon, Valid). Each row visually highlights remaining shelf life through color-coded status badges: "
        "crimson for expired drugs (negative days remaining), amber for drugs expiring within 30 days, and emerald for stable inventory. "
        "This empowers pharmacists to initiate supplier returns or price clearance well before medication expiry."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    h2_2 = doc.add_heading("7.3.14 Analytical Reporting Suite (reports.jsp)", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(6)

    p3 = doc.add_paragraph(
        "The Reports module is the analytical powerhouse of MedStock. It features a versatile reporting toolbar supporting four "
        "distinct report domains: Sales Revenue Report, Purchase Expenditure Report, Inventory Stock Valuation Report, and Expiration "
        "Audit Report. Users select custom start and end dates via native HTML5 date pickers, triggering asynchronous SQL aggregate "
        "queries in `ReportsServlet`. Summary cards display total revenue, units sold, and inventory valuation, while dedicated print "
        "stylesheets (`@media print`) enable professional hardcopy generation for tax and regulatory audits."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)
