# MedStock - Pharmacy Management System

MedStock is a comprehensive, production-grade pharmacy and medicine inventory management web application built with **Java (Jakarta EE 10 / Servlet 6.0)**, **JSP**, and **MySQL**, designed to run on **Apache Tomcat 11.0**.

---

## 🛠️ Technology Stack

- **Application Server:** Apache Tomcat 11.0
- **Java Platform:** Java SE 17+ / Java 21
- **Servlet Specification:** Jakarta Servlet 6.0 (`jakarta.servlet.*`)
- **Database:** MySQL 8.0+ (`medstock` schema)
- **Database Driver:** MySQL Connector/J 26.7.0 (`mysql-connector-j-26.7.0.jar`)
- **Security:** Salted PBKDF2 Password Hashing (`PasswordUtil.java`), Session-based `AuthFilter`
- **Frontend:** Vanilla HTML5, CSS3, JavaScript (AJAX & Fetch API), JSP 3.1

---

## 📁 Project Directory Structure

```text
MedStock/
├── css/
│   └── style.css                     # Global responsive design stylesheet
├── database/
│   ├── schema.sql                    # Full MySQL database creation and schema script
│   └── migration_phase4.sql          # Safe non-destructive migration script
├── docs/
│   ├── MedStock_Project_Documentation_60_Pages.pdf  # Comprehensive academic project documentation
│   └── documentation_generator/      # Python report generation builder scripts
├── js/
│   └── script.js                     # Global client-side helpers and message handling
├── servlet/                          # Java Source Code
│   ├── AuthFilter.java               # Authentication filter protecting application routes
│   ├── BillingServlet.java           # Billing, invoicing, and payment processing
│   ├── DashboardServlet.java         # Analytical KPI metrics and statistics
│   ├── DatabaseConnection.java       # Centralized JDBC connection manager
│   ├── ExpiryServlet.java            # Expiry date monitoring and alerts
│   ├── JsonUtil.java                 # Fast JSON serialization utility
│   ├── LoginServlet.java             # User login and credential validation
│   ├── LogoutServlet.java            # Secure session invalidation
│   ├── MedicineServlet.java          # Medicine inventory CRUD operations
│   ├── PasswordUtil.java             # PBKDF2 with SHA-256 password hashing and validation
│   ├── PurchaseServlet.java          # Purchase orders and supplier stock intake
│   ├── ReportsServlet.java           # Inventory, sales, and purchase report generators
│   ├── SalesServlet.java             # Point of Sale (POS) transaction processing
│   ├── SupplierServlet.java          # Supplier directory management
│   └── TestDatabase.java             # Command-line database connectivity verification tool
├── WEB-INF/
│   ├── web.xml                       # Deployment descriptor (welcome files, session timeout)
│   ├── classes/
│   │   ├── db.properties             # Active database credentials configuration
│   │   └── servlet/                  # Compiled Java .class files
│   └── lib/
│       └── mysql-connector-j-26.7.0.jar # MySQL JDBC Driver
├── billing.html / billing.jsp         # Billing and invoice management
├── dashboard.html / dashboard.jsp     # Operational dashboard and summary metrics
├── expiry.html / expiry.jsp           # Medicine expiration tracking
├── login.html                         # Login authentication page
├── medicine.html / medicine.jsp       # Medicine inventory management
├── purchase.html / purchase.jsp       # Purchase order tracking
├── reports.html / reports.jsp         # Reporting and analytics
├── sales.html / sales.jsp             # Point of Sale and sales order tracking
├── supplier.html / supplier.jsp       # Supplier management
├── db.properties.example              # Sample database configuration template
└── README.md                          # Project documentation and setup guide
```

---

## 🚀 Setup and Installation

### 1. Database Configuration
1. Start your local MySQL server.
2. Initialize the database schema by importing `database/schema.sql`:
   ```bash
   mysql -u root -p < database/schema.sql
   ```
3. Copy or edit `WEB-INF/classes/db.properties` with your database credentials:
   ```properties
   db.url=jdbc:mysql://localhost:3306/medstock?useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=UTC&characterEncoding=UTF-8
   db.user=root
   db.password=your_mysql_password
   ```
4. Verify database connectivity using the built-in test tool:
   ```bash
   java -cp "WEB-INF\classes;WEB-INF\lib\*" servlet.TestDatabase
   ```

### 2. Compilation
To recompile all Java servlets from source:
```bash
javac -cp "..\..\lib\servlet-api.jar;WEB-INF\lib\*" -d "WEB-INF\classes" servlet\*.java
```

### 3. Running the Application
1. Start Apache Tomcat 11.0.
2. Access the application in your browser:
   ```text
   http://localhost:8080/MedStock/login.html
   ```
3. Default administrative credentials:
   - **Username:** `admin`
   - **Password:** `admin123`
