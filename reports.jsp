<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8"%>
<%
    if (session == null || session.getAttribute("username") == null) {
        response.sendRedirect(request.getContextPath() + "/login.html?error=SessionExpired");
        return;
    }
    String loggedUser = (String) session.getAttribute("username");
    String userRole = (String) session.getAttribute("role");
    if (userRole == null) userRole = "ADMIN";
%>
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MedStock - Analytics & Reports</title>
    <link rel="stylesheet" href="css/style.css">
    <style>
        .report-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            margin-bottom: 30px;
        }
        .report-card {
            background: white;
            padding: 24px;
            border-radius: 18px;
            box-shadow: 0 8px 25px rgba(50, 40, 100, 0.08);
            transition: 0.3s;
            cursor: pointer;
            border: 2px solid transparent;
        }
        .report-card:hover, .report-card.active {
            transform: translateY(-5px);
            border-color: #6c4df6;
        }
        .report-card h3 {
            color: #35247d;
            margin-top: 0;
            margin-bottom: 8px;
        }
        .report-card p {
            color: #64748b;
            font-size: 13px;
            margin-bottom: 15px;
        }
        .report-card button {
            width: 100%;
        }
        .date-filter-bar {
            background: white;
            padding: 20px;
            border-radius: 16px;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.06);
            margin-bottom: 25px;
            display: flex;
            gap: 15px;
            align-items: center;
            flex-wrap: wrap;
        }
        .date-filter-bar label {
            font-weight: 600;
            font-size: 13px;
            color: #334155;
        }
        .stat-banner {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-bottom: 20px;
        }
        .stat-item {
            background: #f8fafc;
            border-left: 4px solid #6c4df6;
            padding: 15px 20px;
            border-radius: 8px;
        }
        .stat-item span {
            display: block;
            font-size: 13px;
            color: #64748b;
        }
        .stat-item strong {
            font-size: 20px;
            color: #1e1b4b;
        }
        .sidebar a.active {
            background: rgba(255, 255, 255, 0.28);
            color: #ffffff;
            font-weight: bold;
        }
        @media print {
            .sidebar, .top-bar, .report-grid, .date-filter-bar, .no-print { display: none !important; }
            .main-content { margin-left: 0 !important; padding: 0 !important; }
            .table-box { box-shadow: none !important; border: none !important; }
        }
        @media (max-width: 900px) {
            .report-grid { grid-template-columns: repeat(2, 1fr); }
            .stat-banner { grid-template-columns: 1fr; }
        }
        @media (max-width: 600px) {
            .report-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>

<body>

    <!-- SIDEBAR -->
    <div class="sidebar">
        <h2>MEDSTOCK</h2>
        <a href="dashboard.jsp">Dashboard</a>
        <a href="medicine.jsp">Medicines</a>
        <a href="supplier.jsp">Suppliers</a>
        <a href="purchase.jsp">Purchases</a>
        <a href="sales.jsp">Sales</a>
        <a href="billing.jsp">Billing</a>
        <a href="expiry.jsp">Expiry</a>
        <a href="reports.jsp" class="active">Reports</a>
        <a href="logout">Logout</a>
    </div>

    <!-- MAIN CONTENT -->
    <div class="main-content">

        <!-- TOP BAR -->
        <div class="top-bar">
            <h1>Reports & Analytics</h1>
            <span>Welcome, <%= loggedUser %> (<%= userRole %>)</span>
        </div>

        <!-- REPORT SELECTION CARDS -->
        <div class="report-grid no-print">
            <div class="report-card active" id="card-sales" onclick="selectReport('sales')">
                <h3>🛒 Sales Report</h3>
                <p>Summarize revenue, customers, and medicine sales by date range.</p>
                <button type="button">View Sales Report</button>
            </div>

            <div class="report-card" id="card-purchase" onclick="selectReport('purchase')">
                <h3>📦 Purchase Report</h3>
                <p>Analyze procurement expenditures and supplier purchases.</p>
                <button type="button">View Purchase Report</button>
            </div>

            <div class="report-card" id="card-stock" onclick="selectReport('stock')">
                <h3>📊 Inventory Valuation</h3>
                <p>Current stock levels, low-stock warnings, and total inventory value.</p>
                <button type="button">View Inventory Report</button>
            </div>

            <div class="report-card" id="card-expiry" onclick="selectReport('expiry')">
                <h3>⚠️ Expiry Report</h3>
                <p>Safety audit of expired and soon-to-expire medicines.</p>
                <button type="button">View Expiry Report</button>
            </div>

            <div class="report-card" id="card-supplier" onclick="selectReport('supplier')">
                <h3>🏢 Supplier Analysis</h3>
                <p>Total purchases, spending, and supplier orders summary.</p>
                <button type="button">View Supplier Report</button>
            </div>

            <div class="report-card" id="card-medicine" onclick="selectReport('medicine')">
                <h3>💊 Medicine Catalog</h3>
                <p>Full active medicine list with pricing, batch, and manufacturer.</p>
                <button type="button">View Medicine Report</button>
            </div>
        </div>

        <!-- DATE FILTER BAR (FOR SALES & PURCHASES) -->
        <div class="date-filter-bar no-print" id="dateFilterBar">
            <div>
                <label for="startDate">Start Date:</label>
                <input type="date" id="startDate" style="height:40px; padding:0 10px; border:2px solid #e1e4f2; border-radius:8px;">
            </div>
            <div>
                <label for="endDate">End Date:</label>
                <input type="date" id="endDate" style="height:40px; padding:0 10px; border:2px solid #e1e4f2; border-radius:8px;">
            </div>
            <button onclick="fetchCurrentReport()" style="height:40px; margin-top:16px;">Apply Filter</button>
            <button onclick="resetDates()" class="btn-secondary" style="height:40px; margin-top:16px; background:#64748b;">Reset</button>
            <button onclick="window.print()" style="height:40px; margin-top:16px; margin-left:auto; background:#2563eb;">🖨️ Print Report</button>
        </div>

        <!-- REPORT RESULTS CONTAINER -->
        <div class="table-box" id="reportContainer">
            <h2 id="reportTitle">Report Output</h2>
            <div id="statBanner" class="stat-banner"></div>
            <div style="overflow-x:auto;">
                <table id="reportTable">
                    <thead id="reportTableHead"></thead>
                    <tbody id="reportTableBody">
                        <tr><td style="text-align:center;">Select a report to generate.</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

    </div>

    <!-- JAVASCRIPT -->
    <script>
        let currentType = "sales";

        function escapeHtml(str) {
            if (str === null || str === undefined) return '';
            return String(str).replace(/[&<>"']/g, function(m) {
                switch (m) {
                    case '&': return '&amp;';
                    case '<': return '&lt;';
                    case '>': return '&gt;';
                    case '"': return '&quot;';
                    case "'": return '&#39;';
                    default: return m;
                }
            });
        }

        function selectReport(type) {
            currentType = type;
            document.querySelectorAll(".report-card").forEach(c => c.classList.remove("active"));
            const card = document.getElementById("card-" + type);
            if (card) card.classList.add("active");

            const dateBar = document.getElementById("dateFilterBar");
            if (type === "sales" || type === "purchase") {
                dateBar.style.display = "flex";
            } else {
                dateBar.style.display = "flex"; // Keep print button accessible
            }

            fetchCurrentReport();
        }

        function resetDates() {
            document.getElementById("startDate").value = "";
            document.getElementById("endDate").value = "";
            fetchCurrentReport();
        }

        async function fetchCurrentReport() {
            const startDate = document.getElementById("startDate").value;
            const endDate = document.getElementById("endDate").value;

            let url = "reports?type=" + encodeURIComponent(currentType);
            if (startDate) url += "&startDate=" + encodeURIComponent(startDate);
            if (endDate) url += "&endDate=" + encodeURIComponent(endDate);

            try {
                const res = await fetch(url, { headers: { "Accept": "application/json" } });
                if (res.status === 401) {
                    window.location.href = "login.html?error=SessionExpired";
                    return;
                }
                const data = await res.json();
                renderReport(data);
            } catch (e) {
                console.error("Report fetch error:", e);
            }
        }

        function renderReport(data) {
            const title = document.getElementById("reportTitle");
            const banner = document.getElementById("statBanner");
            const thead = document.getElementById("reportTableHead");
            const tbody = document.getElementById("reportTableBody");

            banner.innerHTML = "";
            thead.innerHTML = "";
            tbody.innerHTML = "";

            if (data.type === "sales") {
                title.textContent = "Sales Performance Report (From MySQL)";
                banner.innerHTML = 
                    '<div class="stat-item">' +
                        '<span>Total Sales Transactions</span>' +
                        '<strong>' + (data.totalSales || 0) + '</strong>' +
                    '</div>' +
                    '<div class="stat-item">' +
                        '<span>Total Units Dispensed</span>' +
                        '<strong>' + (data.totalUnitsSold || 0) + ' units</strong>' +
                    '</div>' +
                    '<div class="stat-item" style="border-left-color: #166534;">' +
                        '<span>Gross Sales Revenue</span>' +
                        '<strong style="color: #166534;">₹' + Number(data.totalRevenue || 0).toFixed(2) + '</strong>' +
                    '</div>';

                thead.innerHTML = 
                    '<tr>' +
                        '<th>Sale #</th>' +
                        '<th>Date</th>' +
                        '<th>Customer</th>' +
                        '<th>Medicine</th>' +
                        '<th>Quantity</th>' +
                        '<th>Amount (₹)</th>' +
                    '</tr>';

                if (data.records && data.records.length > 0) {
                    data.records.forEach(r => {
                        const tr = document.createElement("tr");
                        tr.innerHTML = 
                            '<td><strong>#' + escapeHtml(r.id) + '</strong></td>' +
                            '<td>' + escapeHtml(r.date) + '</td>' +
                            '<td>' + escapeHtml(r.customer) + '</td>' +
                            '<td>' + escapeHtml(r.medicine) + '</td>' +
                            '<td>' + escapeHtml(r.quantity) + '</td>' +
                            '<td><strong>₹' + Number(r.amount).toFixed(2) + '</strong></td>';
                        tbody.appendChild(tr);
                    });
                } else {
                    tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;">No sales records found for this period.</td></tr>';
                }
            }

            else if (data.type === "purchase") {
                title.textContent = "Procurement & Purchase Report";
                banner.innerHTML = 
                    '<div class="stat-item">' +
                        '<span>Total Purchases Recorded</span>' +
                        '<strong>' + (data.totalPurchases || 0) + '</strong>' +
                    '</div>' +
                    '<div class="stat-item">' +
                        '<span>Total Units Acquired</span>' +
                        '<strong>' + (data.totalUnitsPurchased || 0) + ' units</strong>' +
                    '</div>' +
                    '<div class="stat-item" style="border-left-color: #b91c1c;">' +
                        '<span>Total Procurement Cost</span>' +
                        '<strong style="color: #b91c1c;">₹' + Number(data.totalExpense || 0).toFixed(2) + '</strong>' +
                    '</div>';

                thead.innerHTML = 
                    '<tr>' +
                        '<th>Purchase #</th>' +
                        '<th>Date</th>' +
                        '<th>Supplier</th>' +
                        '<th>Medicine</th>' +
                        '<th>Quantity</th>' +
                        '<th>Total Cost (₹)</th>' +
                    '</tr>';

                if (data.records && data.records.length > 0) {
                    data.records.forEach(r => {
                        const tr = document.createElement("tr");
                        tr.innerHTML = 
                            '<td><strong>#' + escapeHtml(r.id) + '</strong></td>' +
                            '<td>' + escapeHtml(r.date) + '</td>' +
                            '<td><strong>' + escapeHtml(r.supplier) + '</strong></td>' +
                            '<td>' + escapeHtml(r.medicine) + '</td>' +
                            '<td>' + escapeHtml(r.quantity) + '</td>' +
                            '<td><strong>₹' + Number(r.amount).toFixed(2) + '</strong></td>';
                        tbody.appendChild(tr);
                    });
                } else {
                    tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;">No purchase records found.</td></tr>';
                }
            }

            else if (data.type === "stock") {
                title.textContent = "Inventory Valuation & Stock Summary";
                banner.innerHTML = 
                    '<div class="stat-item">' +
                        '<span>Registered Medicines</span>' +
                        '<strong>' + (data.totalMedicines || 0) + '</strong>' +
                    '</div>' +
                    '<div class="stat-item">' +
                        '<span>Total Stock Units</span>' +
                        '<strong>' + (data.totalStockQuantity || 0) + ' units</strong>' +
                    '</div>' +
                    '<div class="stat-item" style="border-left-color: #2563eb;">' +
                        '<span>Total Inventory Valuation</span>' +
                        '<strong style="color: #2563eb;">₹' + Number(data.totalInventoryValue || 0).toFixed(2) + '</strong>' +
                    '</div>';

                thead.innerHTML = 
                    '<tr>' +
                        '<th>ID</th>' +
                        '<th>Medicine Name</th>' +
                        '<th>Category</th>' +
                        '<th>Selling Price (₹)</th>' +
                        '<th>Stock Units</th>' +
                        '<th>Inventory Value (₹)</th>' +
                        '<th>Status</th>' +
                    '</tr>';

                if (data.records && data.records.length > 0) {
                    data.records.forEach(r => {
                        const tr = document.createElement("tr");
                        const statusBadge = r.isLowStock 
                            ? '<span class="status low">Low Stock</span>' 
                            : '<span class="status available">Optimal</span>';
                        tr.innerHTML = 
                            '<td>#' + escapeHtml(r.id) + '</td>' +
                            '<td><strong>' + escapeHtml(r.name) + '</strong></td>' +
                            '<td>' + escapeHtml(r.category || "-") + '</td>' +
                            '<td>₹' + Number(r.price).toFixed(2) + '</td>' +
                            '<td><strong>' + escapeHtml(r.stock) + '</strong></td>' +
                            '<td>₹' + Number(r.value).toFixed(2) + '</td>' +
                            '<td>' + statusBadge + '</td>';
                        tbody.appendChild(tr);
                    });
                } else {
                    tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;">No inventory data.</td></tr>';
                }
            }

            else if (data.type === "expiry") {
                title.textContent = "Medicine Expiry Audit Report";
                banner.innerHTML = 
                    '<div class="stat-item" style="border-left-color: #dc2626;">' +
                        '<span>Expired Medicines</span>' +
                        '<strong style="color: #dc2626;">' + (data.expiredCount || 0) + '</strong>' +
                    '</div>' +
                    '<div class="stat-item" style="border-left-color: #d97706;">' +
                        '<span>Expiring in 30 Days</span>' +
                        '<strong style="color: #d97706;">' + (data.expiringSoonCount || 0) + '</strong>' +
                    '</div>' +
                    '<div class="stat-item" style="border-left-color: #166534;">' +
                        '<span>Safe / Valid Medicines</span>' +
                        '<strong style="color: #166534;">' + (data.validCount || 0) + '</strong>' +
                    '</div>';

                thead.innerHTML = 
                    '<tr>' +
                        '<th>ID</th>' +
                        '<th>Medicine Name</th>' +
                        '<th>Batch #</th>' +
                        '<th>Stock</th>' +
                        '<th>Expiry Date</th>' +
                        '<th>Days Left</th>' +
                        '<th>Audit Status</th>' +
                    '</tr>';

                if (data.records && data.records.length > 0) {
                    data.records.forEach(r => {
                        const tr = document.createElement("tr");
                        let badge = '<span class="status available">Valid</span>';
                        if (r.status === "Expired") badge = '<span class="status expired">EXPIRED</span>';
                        else if (r.status === "Expiring Soon") badge = '<span class="status low">EXPIRING SOON</span>';

                        tr.innerHTML = 
                            '<td>#' + escapeHtml(r.id) + '</td>' +
                            '<td><strong>' + escapeHtml(r.name) + '</strong></td>' +
                            '<td><code>' + escapeHtml(r.batchNo || "-") + '</code></td>' +
                            '<td>' + escapeHtml(r.stock) + '</td>' +
                            '<td>' + escapeHtml(r.expiry) + '</td>' +
                            '<td>' + escapeHtml(r.daysLeft) + ' days</td>' +
                            '<td>' + badge + '</td>';
                        tbody.appendChild(tr);
                    });
                } else {
                    tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;">No expiry records found.</td></tr>';
                }
            }

            else if (data.type === "supplier") {
                title.textContent = "Supplier Purchasing Report";
                banner.innerHTML = 
                    '<div class="stat-item">' +
                        '<span>Total Suppliers</span>' +
                        '<strong>' + (data.totalSuppliers || 0) + '</strong>' +
                    '</div>';

                thead.innerHTML = 
                    '<tr>' +
                        '<th>Supplier ID</th>' +
                        '<th>Company Name</th>' +
                        '<th>Phone</th>' +
                        '<th>Email</th>' +
                        '<th>Purchase Orders</th>' +
                        '<th>Total Spend (₹)</th>' +
                    '</tr>';

                if (data.records && data.records.length > 0) {
                    data.records.forEach(r => {
                        const tr = document.createElement("tr");
                        tr.innerHTML = 
                            '<td>#' + escapeHtml(r.id) + '</td>' +
                            '<td><strong>' + escapeHtml(r.name) + '</strong></td>' +
                            '<td>' + escapeHtml(r.phone || "-") + '</td>' +
                            '<td>' + escapeHtml(r.email || "-") + '</td>' +
                            '<td><strong>' + escapeHtml(r.orders) + '</strong></td>' +
                            '<td><strong style="color:#166534;">₹' + Number(r.totalSpent).toFixed(2) + '</strong></td>';
                        tbody.appendChild(tr);
                    });
                } else {
                    tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;">No supplier records found.</td></tr>';
                }
            }

            else {
                // Medicine report
                title.textContent = "Complete Medicine Catalog Report";
                banner.innerHTML = 
                    '<div class="stat-item">' +
                        '<span>Total Catalogued Medicines</span>' +
                        '<strong>' + (data.totalMedicines || 0) + '</strong>' +
                    '</div>';

                thead.innerHTML = 
                    '<tr>' +
                        '<th>ID</th>' +
                        '<th>Medicine Name</th>' +
                        '<th>Category</th>' +
                        '<th>Batch</th>' +
                        '<th>Manufacturer</th>' +
                        '<th>Purchase (₹)</th>' +
                        '<th>Selling (₹)</th>' +
                        '<th>Stock</th>' +
                        '<th>Expiry Date</th>' +
                    '</tr>';

                if (data.records && data.records.length > 0) {
                    data.records.forEach(r => {
                        const tr = document.createElement("tr");
                        tr.innerHTML = 
                            '<td>#' + escapeHtml(r.id) + '</td>' +
                            '<td><strong>' + escapeHtml(r.name) + '</strong></td>' +
                            '<td>' + escapeHtml(r.category || "-") + '</td>' +
                            '<td><code>' + escapeHtml(r.batchNo || "-") + '</code></td>' +
                            '<td>' + escapeHtml(r.manufacturer || "-") + '</td>' +
                            '<td>₹' + Number(r.purchasePrice).toFixed(2) + '</td>' +
                            '<td>₹' + Number(r.sellingPrice).toFixed(2) + '</td>' +
                            '<td><strong>' + escapeHtml(r.stock) + '</strong></td>' +
                            '<td>' + escapeHtml(r.expiry || "-") + '</td>';
                        tbody.appendChild(tr);
                    });
                } else {
                    tbody.innerHTML = '<tr><td colspan="9" style="text-align:center;">No medicines found.</td></tr>';
                }
            }
        }

        document.addEventListener("DOMContentLoaded", () => {
            selectReport("sales");
        });
    </script>

</body>

</html>
