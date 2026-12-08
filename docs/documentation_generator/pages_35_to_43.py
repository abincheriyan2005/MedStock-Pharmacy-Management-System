# pages_35_to_43.py - Chapter 7 Part 3 (Phase 4 Backend Integration & Subsystems)
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from doc_helpers import (
    create_academic_table, create_callout_box, create_code_block,
    set_cell_background, set_cell_margins, set_cell_border
)

def build_page_35(doc):
    """PAGE 35: Phase 4: Backend Integration & Jakarta Servlet Architecture"""
    h = doc.add_heading("7.4 PHASE 4 — BACKEND & DATABASE INTEGRATION", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Phase 4 achieved the definitive technological culmination of MedStock by connecting the responsive frontend interfaces "
        "developed in Phase 3 to a high-performance Java servlet backend and persistent MySQL relational database. Built on "
        "Jakarta EE 10 standards, Phase 4 transformed static web prototypes into a fully transactional enterprise application."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.4.1 Jakarta Servlet Lifecycle and Container Mechanics", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "All MedStock controllers subclass `jakarta.servlet.http.HttpServlet`. When Apache Tomcat starts or receives an initial request, "
        "it manages the servlet through three well-defined lifecycle phases:\n"
        "1. Initialization (`init()`): The container loads the compiled `.class` bytecode from `WEB-INF/classes/servlet/`, instantiates the servlet instance, and invokes `init()` once during application lifecycle.\n"
        "2. Request Handling (`service()`): For each incoming HTTP request, Tomcat allocates a dedicated worker thread from its thread pool and invokes `service()`, which delegates to `doGet()` or `doPost()` based on HTTP method semantics.\n"
        "3. Destruction (`destroy()`): Upon server shutdown or application redeployment, Tomcat invokes `destroy()` to release lingering resources, close open streams, and flush logging buffers."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    h2_2 = doc.add_heading("7.4.2 Servlet Endpoint Inventory", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    headers = ["Servlet Class Name", "URL Mapping Annotation", "Primary Operational Responsibility"]
    rows = [
        ["AuthFilter.java", "@WebFilter(\"/*\")", "Intercepts all requests, validates session tokens, injects cache-control headers"],
        ["LoginServlet.java", "@WebServlet(\"/login\")", "Processes authentication forms, verifies PBKDF2 hashes, initializes sessions"],
        ["LogoutServlet.java", "@WebServlet(\"/logout\")", "Invalidates sessions, flushes security tokens, redirects to login page"],
        ["MedicineServlet.java", "@WebServlet(\"/medicine\")", "Executes CRUD operations on medicines, handles search filtering, outputs JSON"],
        ["SupplierServlet.java", "@WebServlet(\"/supplier\")", "Governs supplier profiles, phone/email validation, outputs vendor directory JSON"],
        ["PurchaseServlet.java", "@WebServlet(\"/purchase\")", "Processes purchase consignments, executes multi-table transaction, increments stock"],
        ["SalesServlet.java", "@WebServlet(\"/sales\")", "Processes counter sales, locks inventory rows, decrements stock, creates bill"],
        ["BillingServlet.java", "@WebServlet(\"/billing\")", "Queries customer invoices, manages payment status (PAID/PENDING), returns line items"],
        ["ExpiryServlet.java", "@WebServlet(\"/expiry\")", "Calculates remaining shelf life using MySQL DATEDIFF, categorizes urgency"],
        ["DashboardServlet.java", "@WebServlet(\"/dashboard-data\")", "Aggregates inventory counts, revenue totals, and feeds for executive console"],
        ["ReportsServlet.java", "@WebServlet(\"/reports\")", "Generates date-filtered financial reports for sales, purchases, stock, and expiry"],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.6, 1.8, 2.9])

def build_page_36(doc):
    """PAGE 36: Phase 4: Database Connection Pooling & Lifecycle Management"""
    h = doc.add_heading("7.4.3 Phase 4 — Database Connectivity Architecture", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "In Java web applications, establishing database connections is computationally expensive. Connection management in MedStock "
        "is centralized in `servlet.DatabaseConnection` (3,078 bytes), ensuring uniform configuration, driver initialization, and "
        "robust fallback mechanisms across diverse deployment environments."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.4.4 Multi-Tiered Configuration Strategy in DatabaseConnection", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "`DatabaseConnection` implements a hierarchical, three-tiered configuration discovery strategy that enables seamless transitions "
        "between local development, classroom demonstration, and production deployment environments:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Priority Tier", "Configuration Source", "Mechanism & Behavioral Details"]
    rows = [
        ["Priority 1 (Highest)", "Operating System Environment Variables", "Reads MEDSTOCK_DB_URL, MEDSTOCK_DB_USER, and MEDSTOCK_DB_PASSWORD; overrides all files for cloud/Docker deployments."],
        ["Priority 2 (Standard)", "Classpath Property File (db.properties)", "Reads WEB-INF/classes/db.properties via ClassLoader resource stream; ideal for server-specific credentials."],
        ["Priority 3 (Fallback)", "Hardcoded Development Defaults", "jdbc:mysql://localhost:3306/medstock with user 'root'; guarantees out-of-the-box local execution during testing."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.3, 2.5])

    h2_2 = doc.add_heading("7.4.5 Driver Loading and Connection Factory Pattern", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p3 = doc.add_paragraph(
        "Inside a static initializer block (`static { ... }`), `DatabaseConnection` explicitly loads the MySQL Connector/J driver class "
        "`Class.forName(\"com.mysql.cj.jdbc.Driver\")`. Explicit driver registration guarantees that the driver class is registered with "
        "Tomcat's webapp classloader, preventing elusive `SQLException: No suitable driver found` errors. The public factory method "
        "`getConnection()` dispenses fresh `java.sql.Connection` instances, which servlets utilize inside `try-with-resources` blocks "
        "to ensure immediate connection release upon query completion."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_37(doc):
    """PAGE 37: Phase 4: Secure Authentication & Filter Pipeline"""
    h = doc.add_heading("7.4.6 Phase 4 — Security Filter Pipeline & Session Protection", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Web security requires defense-in-depth: protecting individual pages is insufficient if the underlying servlet endpoints can "
        "be invoked directly by unauthenticated HTTP clients. MedStock implements a comprehensive security perimeter consisting of "
        "`AuthFilter.java` (3,295 bytes), `LoginServlet.java` (4,416 bytes), and `LogoutServlet.java` (1,368 bytes)."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.4.7 Centralized Route Interception via AuthFilter", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "`AuthFilter` is annotated with `@WebFilter(\"/*\")`, placing it at the front of Tomcat's filter chain for all incoming requests. "
        "Its operational logic enforces three critical security responsibilities:\n"
        "1. Public Resource Whitelisting: Requests for public static assets (`/login.html`, `/css/*`, `/js/*`, `/images/*`, `.css`, `.js`, `.png`) and authentication controllers (`/login`, `/logout`) bypass authentication checks.\n"
        "2. Session Verification: For protected resources (`/dashboard.jsp`, `/medicine`, `/sales`, etc.), the filter inspects `request.getSession(false)`. If null or if `session.getAttribute(\"username\") == null`, unauthenticated access is blocked.\n"
        "3. Context-Aware Redirection: For browser navigation, it redirects to `/login.html?error=SessionExpired`. For AJAX/JSON requests (identified via `Accept: application/json` or `X-Requested-With: XMLHttpRequest`), it returns HTTP 401 Unauthorized with a structured JSON error payload."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    h2_2 = doc.add_heading("7.4.8 Browser Cache Elimination Headers", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p3 = doc.add_paragraph(
        "A common vulnerability in web applications is the 'Back Button Cache' exploit: when a user clicks logout, pressing the browser's "
        "Back button renders cached copies of sensitive pages from local browser memory. MedStock completely closes this vulnerability. "
        "`AuthFilter` and `LogoutServlet` inject HTTP cache-control headers on all protected responses:\n"
        "• `Cache-Control: no-cache, no-store, must-revalidate`\n"
        "• `Pragma: no-cache`\n"
        "• `Expires: 0`\n"
        "These directives mandate that the browser never cache protected pharmacy data locally, guaranteeing that post-logout navigation attempts force a live server request that is promptly gated."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_38(doc):
    """PAGE 38: Module 1: Medicine Management Subsystem"""
    h = doc.add_heading("7.5 MODULE 1 — MEDICINE MANAGEMENT SUBSYSTEM", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The Medicine Management Subsystem is the central catalog engine of MedStock. Engineered in `MedicineServlet.java` (13,867 bytes) "
        "and `medicine.jsp` (16,213 bytes), this module enables comprehensive lifecycle governance of pharmaceutical stock items, "
        "from initial drug catalog registration through pricing updates and physical inventory tracking."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.5.1 Functional Operations and RESTful Mapping", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    headers = ["HTTP Method & Action", "URL / Parameters", "SQL Execution in MedicineServlet", "Operational Result"]
    rows = [
        ["GET (All)", "/medicine", "SELECT * FROM medicines ORDER BY medicine_id DESC", "Serializes entire medicine catalog to JSON array for tabular rendering."],
        ["GET (Search)", "/medicine?search=parac", "SELECT * FROM medicines WHERE medicine_name LIKE ? OR category LIKE ? OR batch_no LIKE ?", "Filters medicines dynamically matching search keyword in name, category, or batch."],
        ["GET (Single)", "/medicine?id=12", "SELECT * FROM medicines WHERE medicine_id = ?", "Fetches individual medicine details to populate modal during edit workflow."],
        ["POST (Add)", "action=add", "INSERT INTO medicines (medicine_name, category, batch_no, manufacturer, purchase_price, selling_price, stock_quantity, expiry_date) VALUES (?,?,?,?,?,?,?,?)", "Inserts new drug record with parameterized PreparedStatements; returns success JSON."],
        ["POST (Update)", "action=update&id=12", "UPDATE medicines SET medicine_name=?, category=?, batch_no=?, manufacturer=?, purchase_price=?, selling_price=?, stock_quantity=?, expiry_date=? WHERE medicine_id=?", "Updates existing medicine attributes; maintains historical transactions intact."],
        ["POST (Delete)", "action=delete&id=12", "DELETE FROM medicines WHERE medicine_id = ?", "Removes medicine record; enforces foreign key referential checks."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 1.4, 2.0, 1.4])

    h2_2 = doc.add_heading("7.5.2 Input Validation and Sanitization", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p2 = doc.add_paragraph(
        "Before executing database writes, `MedicineServlet` enforces server-side validation: drug names cannot be empty; purchase and "
        "selling prices must parse to positive `double` values; stock quantities must be non-negative integers; and expiry dates must match "
        "`YYYY-MM-DD` syntax. Any validation failure immediately aborts processing with HTTP 400 Bad Request and an explicit error explanation."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

def build_page_39(doc):
    """PAGE 39: Module 2: Supplier Management Subsystem"""
    h = doc.add_heading("7.6 MODULE 2 — SUPPLIER MANAGEMENT SUBSYSTEM", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Pharmaceutical procurement depends on verified wholesale distributors. The Supplier Management Subsystem, implemented in "
        "`SupplierServlet.java` (9,509 bytes) and `supplier.jsp` (13,177 bytes), provides structured governance of vendor relationships, "
        "procurement contact profiles, and wholesale supply chain history."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.6.1 Data Integrity and Foreign Key Integration", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "The `suppliers` table (`supplier_id`, `supplier_name`, `phone`, `email`, `address`, `created_at`) maintains a primary key-to-foreign key "
        "relationship with the `purchases` table (`purchases.supplier_id REFERENCES suppliers.supplier_id`). This relational constraint "
        "guarantees that no purchase order can be created for an unverified or nonexistent vendor, and prevents accidental deletion of suppliers "
        "who have active historical purchase consignments."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(6)

    headers = ["Subsystem Operation", "Controller Action", "Validation & Business Rules Enforced in SupplierServlet"]
    rows = [
        ["Directory Listing", "doGet() /supplier", "Returns all suppliers ordered alphabetically; provides fast autocomplete data."],
        ["Vendor Search", "doGet() /supplier?search=...", "Parameterized SQL wildcard search matching supplier name, contact phone, or email."],
        ["Add Supplier", "doPost() action=add", "Enforces non-empty supplier name; trims phone and address; generates unique supplier_id."],
        ["Update Profile", "doPost() action=update", "Updates contact details; immediately synchronizes across purchase order dropdowns."],
        ["Delete Supplier", "doPost() action=delete", "Checks for linked purchase records; blocks deletion if historical transactions exist."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 1.8, 3.0])

    h2_2 = doc.add_heading("7.6.2 Asynchronous Frontend Integration", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p3 = doc.add_paragraph(
        "The supplier frontend interacts with `SupplierServlet` via asynchronous Fetch API requests. Submitting the supplier modal "
        "dispatches form data seamlessly, receives sanitized JSON responses, and refreshes the table DOM without page flickers. "
        "Search input triggers real-time filtering, enabling staff to locate vendor contact numbers in less than one second."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_40(doc):
    """PAGE 40: Module 3: Purchase Order & Stock Replenishment Subsystem"""
    h = doc.add_heading("7.7 MODULE 3 — PURCHASE ORDER & STOCK REPLENISHMENT", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The Purchase Order Subsystem governs wholesale drug procurement and automated inventory replenishment. Implemented in "
        "`PurchaseServlet.java` (12,387 bytes) and `purchase.jsp` (13,515 bytes), this module bridges supplier orders with physical stock levels."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.7.1 Multi-Table Transactional Consignment Processing", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "When an inbound wholesale shipment arrives, recording the purchase requires an atomic multi-table transaction spanning three "
        "distinct database entities: `purchases`, `purchase_items`, and `medicines`. To prevent partial data writes, `PurchaseServlet` "
        "demarcates transactional boundaries using `con.setAutoCommit(false)`:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Transaction Step", "Target Database Table", "SQL Statement / Execution Logic in PurchaseServlet"]
    rows = [
        ["1. Supplier Verification", "suppliers", "SELECT supplier_id FROM suppliers WHERE supplier_id = ? (Ensures vendor exists)"],
        ["2. Master Record Insert", "purchases", "INSERT INTO purchases (supplier_id, purchase_date, total_amount) VALUES (?, ?, ?) (Returns generated purchase_id)"],
        ["3. Line Item Insert", "purchase_items", "INSERT INTO purchase_items (purchase_id, medicine_id, quantity, unit_price, subtotal) VALUES (?, ?, ?, ?, ?)"],
        ["4. Atomic Stock Increment", "medicines", "UPDATE medicines SET stock_quantity = stock_quantity + ? WHERE medicine_id = ?"],
        ["5. Transaction Commit", "Database Engine", "con.commit(); Releases table locks and makes all three updates permanent simultaneously."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 1.6, 3.2])

    h2_2 = doc.add_heading("7.7.2 Automated Financial and Inventory Consistency", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p3 = doc.add_paragraph(
        "By calculating `subtotal = quantity * unit_price` on the server and executing the stock update within the exact same transaction, "
        "MedStock guarantees mathematical and physical consistency. If a database timeout occurs during line-item insertion, `con.rollback()` "
        "is triggered immediately in the `catch` block, ensuring physical inventory is never incremented without a corresponding purchase record."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_41(doc):
    """PAGE 41: Module 4: Point-of-Sale (POS) & Sales Subsystem"""
    h = doc.add_heading("7.8 MODULE 4 — POINT-OF-SALE (POS) & SALES SUBSYSTEM", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The Point-of-Sale (POS) Subsystem is the primary commercial engine of MedStock. Implemented in `SalesServlet.java` (13,366 bytes) "
        "and `sales.jsp` (18,965 bytes), this module handles high-speed counter dispensing, customer receipting, concurrency-safe inventory "
        "deductions, and automated invoice creation."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.8.1 Concurrency-Safe Stock Deduction Mechanics", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "Dispensing prescription drugs during counter rush periods requires robust concurrency protection. `SalesServlet` implements "
        "a multi-stage pessimistic row-locking protocol to guarantee that items cannot be oversold under any circumstances:"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Execution Step", "Technical Mechanism", "Concurrency Protection & Failure Recovery"]
    rows = [
        ["1. Lock Medicine Row", "SELECT ... FOR UPDATE", "Acquires exclusive write lock on medicine record; queues concurrent counter attempts."],
        ["2. Validate Stock Balance", "currentStock >= requestedQty", "If requested quantity > available stock, transaction rolls back with HTTP 409 Conflict."],
        ["3. Insert Sale Master", "INSERT INTO sales", "Records customer name, sale timestamp, and total price; retrieves generated sale_id."],
        ["4. Insert Sale Line Item", "INSERT INTO sale_items", "Binds sale_id, medicine_id, quantity, unit price, and line subtotal."],
        ["5. Decrement Stock Guard", "UPDATE ... stock_quantity >= ?", "Deducts stock atomically: UPDATE medicines SET stock_quantity = stock_quantity - ? WHERE medicine_id = ? AND stock_quantity >= ?."],
        ["6. Create Billing Entry", "INSERT INTO billings", "Automatically creates linked billing record with payment method (Cash/Card/UPI) and status 'PAID'."],
        ["7. Commit Transaction", "con.commit()", "Atomically finalizes sale, stock deduction, and billing invoice simultaneously."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 1.8, 3.0])

    p3 = doc.add_paragraph(
        "This architectural workflow completely eliminates the phantom inventory phenomenon. If two cashiers attempt to sell the last 3 "
        "units of Paracetamol simultaneously, the first transaction locks the row, completes the sale, and decrements stock to 0. "
        "The second transaction acquires the lock, detects zero remaining stock, triggers `con.rollback()`, and informs the cashier that "
        "the requested item has already been dispensed."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_42(doc):
    """PAGE 42: Module 5: Billing & Automated Invoicing Subsystem"""
    h = doc.add_heading("7.9 MODULE 5 — BILLING & AUTOMATED INVOICING", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "The Billing Subsystem manages financial settlement, invoice generation, payment method categorization, and patient receipts. "
        "Engineered in `BillingServlet.java` (11,207 bytes) and `billing.jsp` (14,066 bytes), this module guarantees that every commercial "
        "dispensation corresponds to a legally valid, itemized invoice."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.9.1 Automatic Billing Creation and Relational Mapping", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "Unlike disconnected legacy systems where cashiers must manually re-enter sales details into a separate billing tool, "
        "MedStock automates billing at the database layer. When `SalesServlet` commits a sale, it automatically inserts a corresponding "
        "row into `billings` with a 1-to-1 foreign key constraint on `sale_id` (`UNIQUE (sale_id)`):"
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(4)

    headers = ["Invoice Attribute", "Database Field in billings", "Relational Source & Purpose"]
    rows = [
        ["Invoice ID", "billing_id INT AUTO_INCREMENT", "Unique serial tax invoice identifier for patient receipting."],
        ["Sale Reference", "sale_id INT NOT NULL UNIQUE", "Direct foreign key linking invoice to master sales record in sales table."],
        ["Billing Date & Time", "bill_date DATETIME", "Exact server-side timestamp of commercial financial transaction."],
        ["Payment Method", "payment_method VARCHAR(30)", "Categorizes settlement method: 'Cash', 'Credit Card', 'Debit Card', or 'UPI'."],
        ["Total Billed Amount", "amount DECIMAL(10,2)", "Gross settlement amount, strictly synchronized with sales.total_amount."],
        ["Settlement Status", "payment_status VARCHAR(20)", "Current accounting state: 'PAID', 'PENDING', or 'REFUNDED'."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.0, 2.8])

    h2_2 = doc.add_heading("7.9.2 Detailed Itemized Invoice Generation", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p3 = doc.add_paragraph(
        "When pharmacy staff click 'View Invoice' in `billing.jsp`, the interface queries `/billing?id=...`. `BillingServlet` executes "
        "a relational JOIN query linking `billings`, `sales`, `sale_items`, and `medicines`. It constructs an itemized JSON payload "
        "containing customer name, date, payment method, and individual line items with unit prices and subtotals, rendering a printable receipt."
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

def build_page_43(doc):
    """PAGE 43: Module 6 & 7: Expiry Monitoring & Reporting Subsystems"""
    h = doc.add_heading("7.10 MODULES 6 & 7 — EXPIRY RADAR & ANALYTICAL REPORTS", level=1)
    h.paragraph_format.space_before = Pt(0)
    h.paragraph_format.space_after = Pt(8)

    p1 = doc.add_paragraph(
        "Clinical safety and executive decision support are delivered through Module 6 (Expiry Management) and Module 7 (Analytical Reporting), "
        "implemented in `ExpiryServlet.java` (4,929 bytes), `ReportsServlet.java` (18,313 bytes), `expiry.jsp`, and `reports.jsp`."
    )
    p1.paragraph_format.line_spacing = 1.15
    p1.paragraph_format.space_after = Pt(8)

    h2 = doc.add_heading("7.10.1 Module 6: Expiry Surveillance Algorithm (ExpiryServlet)", level=2)
    h2.paragraph_format.space_before = Pt(6)
    h2.paragraph_format.space_after = Pt(6)

    p2 = doc.add_paragraph(
        "`ExpiryServlet` dynamically queries the database using interval filters: `?filter=expired`, `?filter=expiring&days=30`, or `?filter=all`. "
        "It executes parameterized queries such as `SELECT *, DATEDIFF(expiry_date, CURDATE()) AS days_left FROM medicines WHERE expiry_date <= DATE_ADD(CURDATE(), INTERVAL ? DAY)`. "
        "The servlet tags each medicine with its calculated status ('Expired', 'Expiring Soon', 'Valid') and assigns CSS visual classes, "
        "enabling instant visual triage of perishable stock."
    )
    p2.paragraph_format.line_spacing = 1.15
    p2.paragraph_format.space_after = Pt(8)

    h2_2 = doc.add_heading("7.10.2 Module 7: Multi-Criteria Analytical Reporting (ReportsServlet)", level=2)
    h2_2.paragraph_format.space_before = Pt(6)
    h2_2.paragraph_format.space_after = Pt(4)

    p3 = doc.add_paragraph(
        "`ReportsServlet` handles multi-criteria business intelligence queries across four distinct report domains:"
    )
    p3.paragraph_format.line_spacing = 1.15
    p3.paragraph_format.space_after = Pt(4)

    headers = ["Report Domain", "Query Criteria & SQL Aggregate Functions", "Computed Executive Metrics"]
    rows = [
        ["Sales Revenue Report", "SELECT SUM(total_amount), SUM(quantity) FROM sales WHERE DATE(sale_date) BETWEEN ? AND ?", "Gross revenue, transaction volume, units sold, average order value."],
        ["Purchase Expense Report", "SELECT SUM(total_amount), SUM(quantity) FROM purchases WHERE purchase_date BETWEEN ? AND ?", "Total procurement expense, supplier order counts, units purchased."],
        ["Stock Valuation Report", "SELECT SUM(stock_quantity), SUM(purchase_price * stock_quantity) FROM medicines", "Total physical units in stock, total inventory capital asset value."],
        ["Expiry Audit Report", "SELECT COUNT(*) FROM medicines WHERE DATEDIFF(expiry_date, CURDATE()) <= 30", "Count of expired units, count of near-expiry units, at-risk capital value."],
    ]
    create_academic_table(doc, headers, rows, col_widths=[1.5, 2.7, 2.1])
