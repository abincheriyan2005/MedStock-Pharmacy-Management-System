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
    <title>MedStock - Expiry Tracking</title>
    <link rel="stylesheet" href="css/style.css">
    <style>
        .filter-buttons {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
            flex-wrap: wrap;
        }
        .filter-btn {
            background: #ffffff !important;
            color: #35247d !important;
            border: 2px solid #e1e4f2 !important;
            padding: 8px 16px !important;
            border-radius: 20px !important;
            font-size: 14px !important;
            font-weight: 600 !important;
            cursor: pointer;
            transition: 0.2s;
        }
        .filter-btn.active, .filter-btn:hover {
            background: #6c4df6 !important;
            color: #ffffff !important;
            border-color: #6c4df6 !important;
        }
        .sidebar a.active {
            background: rgba(255, 255, 255, 0.28);
            color: #ffffff;
            font-weight: bold;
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
        <a href="expiry.jsp" class="active">Expiry</a>
        <a href="reports.jsp">Reports</a>
        <a href="logout">Logout</a>
    </div>

    <!-- MAIN CONTENT -->
    <div class="main-content">

        <!-- TOP BAR -->
        <div class="top-bar">
            <h1>Expiry & Safety Tracking</h1>
            <span>Welcome, <%= loggedUser %> (<%= userRole %>)</span>
        </div>

        <div class="table-box">
            <h2>Medicine Expiry Monitoring</h2>
            <p style="color: #64748b; margin-bottom: 20px; font-size: 14px;">
                Track medicines nearing expiration to prevent dispensing unsafe stock and schedule supplier returns.
            </p>

            <div class="filter-buttons">
                <button class="filter-btn active" onclick="setFilter('all', this, 30)">All Tracked Medicines</button>
                <button class="filter-btn" onclick="setFilter('expiring', this, 30)">Expiring in 30 Days</button>
                <button class="filter-btn" onclick="setFilter('expiring', this, 90)">Expiring in 90 Days</button>
                <button class="filter-btn" onclick="setFilter('expired', this, 30)">Already Expired</button>
            </div>

            <div style="overflow-x:auto;">
                <table>
                    <thead>
                        <tr>
                            <th>Medicine ID</th>
                            <th>Medicine Name</th>
                            <th>Category</th>
                            <th>Batch #</th>
                            <th>Stock Qty</th>
                            <th>Expiry Date</th>
                            <th>Days Remaining</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody id="expiryTableBody">
                        <tr><td colspan="8" style="text-align:center;">Loading expiry data from MySQL...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

    </div>

    <!-- JAVASCRIPT -->
    <script>
        let currentFilter = "all";
        let currentDays = 30;

        function escapeHtml(text) {
            if (text === null || text === undefined) return "";
            return String(text)
                .replace(/&/g, "&amp;")
                .replace(/</g, "&lt;")
                .replace(/>/g, "&gt;")
                .replace(/"/g, "&quot;")
                .replace(/'/g, "&#039;");
        }

        async function loadExpiry(filter, days) {
            if (!filter) filter = "all";
            if (!days) days = 30;
            try {
                let url = "expiry?filter=" + encodeURIComponent(filter);
                if (filter === "expiring") {
                    url += "&days=" + days;
                }

                const res = await fetch(url, { headers: { "Accept": "application/json" } });
                if (res.status === 401) {
                    window.location.href = "login.html?error=SessionExpired";
                    return;
                }
                const list = await res.json();
                renderTable(list);
            } catch (e) {
                console.error("Expiry load error:", e);
                document.getElementById("expiryTableBody").innerHTML =
                    '<tr><td colspan="8" style="text-align:center;color:red;">Error loading expiry records.</td></tr>';
            }
        }

        function setFilter(filter, btn, days) {
            if (days === undefined) days = 30;
            currentFilter = filter;
            currentDays = days;
            document.querySelectorAll(".filter-btn").forEach(function(b) {
                b.classList.remove("active");
            });
            btn.classList.add("active");
            loadExpiry(filter, days);
        }

        function renderTable(list) {
            const tbody = document.getElementById("expiryTableBody");
            if (!list || list.length === 0) {
                tbody.innerHTML = '<tr><td colspan="8" style="text-align:center;color:#166534;font-weight:600;">✓ No medicines matching this criteria.</td></tr>';
                return;
            }

            tbody.innerHTML = "";
            list.forEach(function(m) {
                const tr = document.createElement("tr");

                let statusBadge = '<span class="status available">Valid</span>';
                if (m.statusClass === "expired") {
                    statusBadge = '<span class="status expired">EXPIRED</span>';
                } else if (m.statusClass === "low") {
                    statusBadge = '<span class="status low">' + escapeHtml(m.status) + '</span>';
                }

                let daysText = "-";
                if (typeof m.daysLeft === "number") {
                    if (m.daysLeft < 0) {
                        daysText = Math.abs(m.daysLeft) + " days overdue";
                    } else if (m.daysLeft === 0) {
                        daysText = "Expires today";
                    } else {
                        daysText = m.daysLeft + " days";
                    }
                }

                const nameText = m.name ? escapeHtml(m.name) : "-";
                const categoryText = m.category ? escapeHtml(m.category) : "-";
                const batchText = m.batchNo ? escapeHtml(m.batchNo) : "-";
                const expiryText = m.expiry ? escapeHtml(m.expiry) : "-";
                const stockText = (m.stock !== undefined) ? m.stock : 0;

                tr.innerHTML = '<td><strong>#' + m.id + '</strong></td>' +
                               '<td><strong>' + nameText + '</strong></td>' +
                               '<td>' + categoryText + '</td>' +
                               '<td><code>' + batchText + '</code></td>' +
                               '<td><strong>' + stockText + '</strong></td>' +
                               '<td>' + expiryText + '</td>' +
                               '<td>' + daysText + '</td>' +
                               '<td>' + statusBadge + '</td>';
                tbody.appendChild(tr);
            });
        }

        document.addEventListener("DOMContentLoaded", function() {
            loadExpiry("all", 30);
        });
    </script>

</body>

</html>
