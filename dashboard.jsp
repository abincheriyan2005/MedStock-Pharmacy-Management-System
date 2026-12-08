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
    <title>MedStock - Pharmacy Management Dashboard</title>
    <link rel="stylesheet" href="css/style.css">
    <style>
        .dashboard-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 25px;
            margin-top: 25px;
        }
        .dashboard-box {
            background: white;
            padding: 25px;
            border-radius: 20px;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.08);
        }
        .dashboard-box h2 {
            margin-top: 0;
            margin-bottom: 20px;
            color: #35247d;
        }
        .recent-sale, .stock-item, .expiry-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 14px;
            margin-bottom: 10px;
            background: #f7f6ff;
            border-radius: 12px;
        }
        .recent-sale div, .stock-item div, .expiry-item div {
            display: flex;
            flex-direction: column;
            gap: 5px;
        }
        .recent-sale small, .stock-item small, .expiry-item small {
            color: #777;
        }
        .stock-warning {
            background: #fff0cf;
            color: #b56a00;
            padding: 6px 12px;
            border-radius: 20px;
            font-weight: bold;
        }
        .expiry-warning {
            background: #ffe1e1;
            color: #c62828;
            padding: 6px 12px;
            border-radius: 20px;
            font-size: 13px;
            font-weight: bold;
        }
        .empty-message {
            text-align: center;
            color: #888;
            padding: 20px;
        }
        .sidebar a.active {
            background: rgba(255, 255, 255, 0.28);
            color: #ffffff;
            font-weight: bold;
        }
        @media (max-width: 900px) {
            .dashboard-grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>

<body>

    <!-- SIDEBAR -->
    <div class="sidebar">
        <h2>MEDSTOCK</h2>
        <a href="dashboard.jsp" class="active">Dashboard</a>
        <a href="medicine.jsp">Medicines</a>
        <a href="supplier.jsp">Suppliers</a>
        <a href="purchase.jsp">Purchases</a>
        <a href="sales.jsp">Sales</a>
        <a href="billing.jsp">Billing</a>
        <a href="expiry.jsp">Expiry</a>
        <a href="reports.jsp">Reports</a>
        <a href="logout">Logout</a>
    </div>

    <!-- MAIN CONTENT -->
    <div class="main-content">

        <!-- TOP BAR -->
        <div class="top-bar">
            <h1>Pharmacy Dashboard</h1>
            <span>Welcome, <%= loggedUser %> (<%= userRole %>)</span>
        </div>

        <!-- STATISTICS CARDS -->
        <div class="cards">
            <div class="card">
                <h3>Total Medicines</h3>
                <p id="medicineCount">0</p>
            </div>
            <div class="card">
                <h3>Available Stock</h3>
                <p id="stockCount">0</p>
            </div>
            <div class="card">
                <h3>Registered Suppliers</h3>
                <p id="supplierCount">0</p>
            </div>
            <div class="card">
                <h3>Low Stock Alerts</h3>
                <p id="lowStockCount">0</p>
            </div>
        </div>

        <!-- QUICK ACTIONS -->
        <div class="dashboard-section">
            <h2>Quick Actions</h2>
            <div class="quick-actions">
                <a href="medicine.jsp">+ Add Medicine</a>
                <a href="supplier.jsp">+ Add Supplier</a>
                <a href="purchase.jsp">📦 Record Purchase</a>
                <a href="sales.jsp">🛒 Record Sale</a>
            </div>
        </div>

        <!-- INFORMATION SECTION -->
        <div class="dashboard-grid">

            <!-- RECENT SALES -->
            <div class="dashboard-box">
                <h2>Recent Sales</h2>
                <div id="recentSales">
                    <p class="empty-message">Loading sales records...</p>
                </div>
            </div>

            <!-- LOW STOCK MEDICINES -->
            <div class="dashboard-box">
                <h2>Low Stock Medicines (&le; 10 units)</h2>
                <div id="lowStockList">
                    <p class="empty-message">Checking inventory status...</p>
                </div>
            </div>

            <!-- EXPIRY ALERTS -->
            <div class="dashboard-box">
                <h2>Expiry Alerts (Next 30 Days)</h2>
                <div id="expiryList">
                    <p class="empty-message">Checking medicine expiry dates...</p>
                </div>
            </div>

            <!-- SYSTEM SUMMARY -->
            <div class="dashboard-box">
                <h2>System Summary</h2>
                <div class="stock-item">
                    <div>
                        <strong>Medicine Catalog</strong>
                        <small>Total active medicines</small>
                    </div>
                    <strong id="medicineSummary">0</strong>
                </div>
                <div class="stock-item">
                    <div>
                        <strong>Active Suppliers</strong>
                        <small>Approved vendors</small>
                    </div>
                    <strong id="supplierSummary">0</strong>
                </div>
                <div class="stock-item">
                    <div>
                        <strong>Purchase Orders</strong>
                        <small>Total purchase transactions</small>
                    </div>
                    <strong id="purchaseSummary">0</strong>
                </div>
                <div class="stock-item">
                    <div>
                        <strong>Sales Transactions</strong>
                        <small>Total customer sales recorded</small>
                    </div>
                    <strong id="salesSummary">0</strong>
                </div>
                <div class="stock-item">
                    <div>
                        <strong>Total Sales Revenue</strong>
                        <small>Gross revenue from sales</small>
                    </div>
                    <strong id="revenueSummary">₹0.00</strong>
                </div>
            </div>

        </div>

    </div>

    <!-- JAVASCRIPT: Fetch live MySQL data via DashboardServlet -->
    <script>
        function escapeHtml(text) {
            if (text === null || text === undefined) return "";
            return String(text)
                .replace(/&/g, "&amp;")
                .replace(/</g, "&lt;")
                .replace(/>/g, "&gt;")
                .replace(/"/g, "&quot;")
                .replace(/'/g, "&#039;");
        }

        async function loadLiveDashboard() {
            try {
                const response = await fetch("dashboard-data", {
                    headers: { "Accept": "application/json" }
                });

                if (response.status === 401) {
                    window.location.href = "login.html?error=SessionExpired";
                    return;
                }

                if (!response.ok) {
                    throw new Error("HTTP error " + response.status);
                }

                const data = await response.json();

                // Update Cards
                document.getElementById("medicineCount").textContent = data.medicineCount || 0;
                document.getElementById("stockCount").textContent = data.stockCount || 0;
                document.getElementById("supplierCount").textContent = data.supplierCount || 0;
                document.getElementById("lowStockCount").textContent = data.lowStockCount || 0;

                // Update System Summary Box
                document.getElementById("medicineSummary").textContent = data.medicineCount || 0;
                document.getElementById("supplierSummary").textContent = data.supplierCount || 0;
                document.getElementById("purchaseSummary").textContent = data.purchaseCount || 0;
                document.getElementById("salesSummary").textContent = data.salesCount || 0;
                document.getElementById("revenueSummary").textContent = "₹" + Number(data.totalSalesRevenue || 0).toFixed(2);

                // Populate Recent Sales
                const recentSalesDiv = document.getElementById("recentSales");
                if (data.recentSales && data.recentSales.length > 0) {
                    recentSalesDiv.innerHTML = "";
                    data.recentSales.forEach(function(sale) {
                        const item = document.createElement("div");
                        item.className = "recent-sale";
                        const dateText = sale.date ? sale.date.split(" ")[0] : "";
                        item.innerHTML = '<div>' +
                                         '<strong>' + escapeHtml(sale.medicine) + '</strong>' +
                                         '<small>Customer: ' + escapeHtml(sale.customer || "General Walk-in") + ' | Qty: ' + sale.quantity + '</small>' +
                                         '</div>' +
                                         '<div>' +
                                         '<strong style="color: #2e7d32;">₹' + Number(sale.total || 0).toFixed(2) + '</strong>' +
                                         '<small>' + dateText + '</small>' +
                                         '</div>';
                        recentSalesDiv.appendChild(item);
                    });
                } else {
                    recentSalesDiv.innerHTML = '<p class="empty-message">No sales recorded yet.</p>';
                }

                // Populate Low Stock
                const lowStockDiv = document.getElementById("lowStockList");
                if (data.lowStockList && data.lowStockList.length > 0) {
                    lowStockDiv.innerHTML = "";
                    data.lowStockList.forEach(function(med) {
                        const item = document.createElement("div");
                        item.className = "stock-item";
                        item.innerHTML = '<div>' +
                                         '<strong>' + escapeHtml(med.name) + '</strong>' +
                                         '<small>Category: ' + escapeHtml(med.category || "General") + ' | ID: #' + med.id + '</small>' +
                                         '</div>' +
                                         '<span class="stock-warning">' + med.quantity + ' in stock</span>';
                        lowStockDiv.appendChild(item);
                    });
                } else {
                    lowStockDiv.innerHTML = '<p class="empty-message" style="color: #2e7d32;">✓ All medicines have sufficient inventory.</p>';
                }

                // Populate Expiry Alerts
                const expiryDiv = document.getElementById("expiryList");
                if (data.expiryList && data.expiryList.length > 0) {
                    expiryDiv.innerHTML = "";
                    data.expiryList.forEach(function(med) {
                        const item = document.createElement("div");
                        item.className = "expiry-item";
                        item.innerHTML = '<div>' +
                                         '<strong>' + escapeHtml(med.name) + '</strong>' +
                                         '<small>Expiry Date: ' + escapeHtml(med.expiry) + ' | ID: #' + med.id + '</small>' +
                                         '</div>' +
                                         '<span class="expiry-warning">' + escapeHtml(med.status) + '</span>';
                        expiryDiv.appendChild(item);
                    });
                } else {
                    expiryDiv.innerHTML = '<p class="empty-message" style="color: #2e7d32;">✓ No medicines expiring within 30 days.</p>';
                }

            } catch (err) {
                console.error("Dashboard data load error:", err);
            }
        }

        document.addEventListener("DOMContentLoaded", function() {
            loadLiveDashboard();
        });
    </script>

</body>

</html>