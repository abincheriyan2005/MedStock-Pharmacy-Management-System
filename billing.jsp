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
    <title>MedStock - Billing & Invoices</title>
    <link rel="stylesheet" href="css/style.css">
    <style>
        .invoice-card {
            background: white;
            padding: 35px;
            border-radius: 20px;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
            max-width: 700px;
            margin: 0 auto 30px auto;
        }
        .invoice-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 2px solid #f1f1f1;
            padding-bottom: 20px;
            margin-bottom: 20px;
        }
        .invoice-header h2 {
            margin: 0;
            color: #35247d;
            font-size: 26px;
        }
        .invoice-details {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
            margin-bottom: 25px;
            font-size: 14px;
        }
        .invoice-details div {
            display: flex;
            flex-direction: column;
            gap: 4px;
        }
        .invoice-table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 25px;
        }
        .invoice-table th, .invoice-table td {
            padding: 12px;
            border-bottom: 1px solid #eee;
            text-align: left;
        }
        .invoice-table th {
            background: #f8fafc;
            color: #475569;
        }
        .invoice-total-section {
            border-top: 2px solid #25205f;
            padding-top: 15px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .sidebar a.active {
            background: rgba(255, 255, 255, 0.28);
            color: #ffffff;
            font-weight: bold;
        }
        .btn-print {
            background: linear-gradient(135deg, #2563eb, #1d4ed8) !important;
            color: white;
            padding: 10px 22px;
            font-weight: 600;
            border-radius: 8px;
            cursor: pointer;
            border: none;
        }

        /* Print styles */
        @media print {
            body { background: white !important; }
            .sidebar, .top-bar, .no-print, .table-box { display: none !important; }
            .main-content { margin-left: 0 !important; padding: 0 !important; }
            .invoice-card { box-shadow: none !important; border: 1px solid #ddd; max-width: 100% !important; }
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
        <a href="billing.jsp" class="active">Billing</a>
        <a href="expiry.jsp">Expiry</a>
        <a href="reports.jsp">Reports</a>
        <a href="logout">Logout</a>
    </div>

    <!-- MAIN CONTENT -->
    <div class="main-content">

        <!-- TOP BAR -->
        <div class="top-bar">
            <h1>Billing & Invoices</h1>
            <span>Welcome, <%= loggedUser %> (<%= userRole %>)</span>
        </div>

        <!-- ACTIVE INVOICE VIEW -->
        <div class="invoice-card" id="invoiceCard">
            <div class="invoice-header">
                <div>
                    <h2>MEDSTOCK PHARMACY</h2>
                    <p style="color: #64748b; font-size: 13px; margin: 4px 0 0 0;">Official Sales Tax Invoice & Cash Memo</p>
                </div>
                <div style="text-align: right;">
                    <div style="font-size: 18px; font-weight: bold; color: #35247d;" id="invoiceBillId">Bill #000</div>
                    <span class="status available" id="invoicePaymentStatus">PAID</span>
                </div>
            </div>

            <div class="invoice-details">
                <div>
                    <span style="color:#64748b;">Customer / Patient:</span>
                    <strong id="invoiceCustomer" style="font-size:16px;">General Customer</strong>
                </div>
                <div>
                    <span style="color:#64748b;">Billing Date & Time:</span>
                    <strong id="invoiceDate">-</strong>
                </div>
                <div>
                    <span style="color:#64748b;">Linked Sale ID:</span>
                    <strong id="invoiceSaleId">#0</strong>
                </div>
                <div>
                    <span style="color:#64748b;">Payment Method:</span>
                    <strong id="invoicePaymentMethod">Cash</strong>
                </div>
            </div>

            <table class="invoice-table">
                <thead>
                    <tr>
                        <th>Item Description</th>
                        <th>Qty</th>
                        <th>Rate (₹)</th>
                        <th style="text-align: right;">Subtotal (₹)</th>
                    </tr>
                </thead>
                <tbody id="invoiceItemsBody">
                    <tr><td colspan="4" style="text-align:center;">Select an invoice below to preview.</td></tr>
                </tbody>
            </table>

            <div class="invoice-total-section">
                <div>
                    <button class="btn-print no-print" onclick="window.print()">🖨️ Print Invoice</button>
                </div>
                <div style="text-align: right;">
                    <span style="color: #64748b; font-size: 14px;">Grand Total:</span>
                    <div style="font-size: 26px; font-weight: bold; color: #166534;" id="invoiceGrandTotal">₹0.00</div>
                </div>
            </div>
        </div>

        <!-- BILLING HISTORY TABLE -->
        <div class="table-box no-print">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px; flex-wrap: wrap;">
                <h2>All Issued Invoices</h2>
                <div>
                    <input type="text" id="billSearch" placeholder="Filter by customer or bill ID..." oninput="filterBills()"
                           style="height:42px; padding:0 12px; border:2px solid #e1e4f2; border-radius:8px;">
                </div>
            </div>

            <div style="overflow-x:auto;">
                <table>
                    <thead>
                        <tr>
                            <th>Bill #</th>
                            <th>Date</th>
                            <th>Sale #</th>
                            <th>Customer</th>
                            <th>Items</th>
                            <th>Payment</th>
                            <th>Amount</th>
                            <th>Status</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody id="billsTableBody">
                        <tr><td colspan="9" style="text-align:center;">Loading billing records...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

    </div>

    <!-- JAVASCRIPT -->
    <script>
        let allBills = [];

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

        async function loadBills() {
            try {
                const res = await fetch("billing", { headers: { "Accept": "application/json" } });
                if (res.status === 401) {
                    window.location.href = "login.html?error=SessionExpired";
                    return;
                }
                allBills = await res.json();
                renderBillsTable(allBills);

                // If URL has ?saleId=... or ?id=..., load that specific bill immediately
                const params = new URLSearchParams(window.location.search);
                const targetSaleId = params.get("saleId");
                const targetBillId = params.get("id");

                if (targetSaleId) {
                    loadSingleBill("saleId=" + targetSaleId);
                } else if (targetBillId) {
                    loadSingleBill("id=" + targetBillId);
                } else if (allBills.length > 0) {
                    // Preview most recent bill
                    loadSingleBill("id=" + allBills[0].billingId);
                }

            } catch (e) {
                console.error("Error loading bills:", e);
                document.getElementById("billsTableBody").innerHTML =
                    '<tr><td colspan="9" style="text-align:center;color:red;">Error loading billing history.</td></tr>';
            }
        }

        function renderBillsTable(list) {
            const tbody = document.getElementById("billsTableBody");
            if (!list || list.length === 0) {
                tbody.innerHTML = '<tr><td colspan="9" style="text-align:center;">No bills issued yet.</td></tr>';
                return;
            }

            tbody.innerHTML = "";
            list.forEach(b => {
                const tr = document.createElement("tr");
                const dateVal = b.date ? b.date.split(" ")[0] : "-";
                tr.innerHTML = 
                    '<td><strong>#' + escapeHtml(b.billingId) + '</strong></td>' +
                    '<td>' + escapeHtml(dateVal) + '</td>' +
                    '<td>#' + escapeHtml(b.saleId) + '</td>' +
                    '<td><strong>' + escapeHtml(b.customer) + '</strong></td>' +
                    '<td>' + escapeHtml(b.medicine) + ' (Qty: ' + escapeHtml(b.quantity) + ')</td>' +
                    '<td>' + escapeHtml(b.paymentMethod || "Cash") + '</td>' +
                    '<td><strong style="color:#2e7d32;">₹' + Number(b.amount).toFixed(2) + '</strong></td>' +
                    '<td><span class="status available">' + escapeHtml(b.status || "PAID") + '</span></td>' +
                    '<td>' +
                        '<button class="btn-print" style="padding:5px 12px; font-size:12px;" onclick="loadSingleBill(\'id=' + encodeURIComponent(b.billingId) + '\')">View / Print</button>' +
                    '</td>';
                tbody.appendChild(tr);
            });
        }

        function filterBills() {
            const query = document.getElementById("billSearch").value.toLowerCase().trim();
            const filtered = allBills.filter(b =>
                (b.customer && b.customer.toLowerCase().includes(query)) ||
                String(b.billingId).includes(query) ||
                String(b.saleId).includes(query)
            );
            renderBillsTable(filtered);
        }

        async function loadSingleBill(queryString) {
            try {
                const res = await fetch("billing?" + queryString, { headers: { "Accept": "application/json" } });
                if (!res.ok) throw new Error("Bill not found");
                const bill = await res.json();

                document.getElementById("invoiceBillId").textContent = "Bill #" + bill.billingId;
                document.getElementById("invoiceCustomer").textContent = bill.customer || "General Walk-in Customer";
                document.getElementById("invoiceDate").textContent = bill.date || new Date().toLocaleString();
                document.getElementById("invoiceSaleId").textContent = "#" + bill.saleId;
                document.getElementById("invoicePaymentMethod").textContent = bill.paymentMethod || "Cash";
                document.getElementById("invoiceGrandTotal").textContent = "₹" + Number(bill.amount).toFixed(2);
                document.getElementById("invoicePaymentStatus").textContent = bill.status || "PAID";

                const itemsBody = document.getElementById("invoiceItemsBody");
                itemsBody.innerHTML = "";

                if (bill.items && bill.items.length > 0) {
                    bill.items.forEach(it => {
                        const tr = document.createElement("tr");
                        tr.innerHTML = 
                            '<td><strong>' + escapeHtml(it.medicineName) + '</strong></td>' +
                            '<td>' + escapeHtml(it.quantity) + '</td>' +
                            '<td>₹' + Number(it.unitPrice).toFixed(2) + '</td>' +
                            '<td style="text-align: right; font-weight: 600;">₹' + Number(it.subtotal).toFixed(2) + '</td>';
                        itemsBody.appendChild(tr);
                    });
                } else {
                    itemsBody.innerHTML = '<tr><td colspan="4" style="text-align:center;">General Pharmacy Item - Total: ₹' + Number(bill.amount).toFixed(2) + '</td></tr>';
                }

                // Scroll to invoice view
                document.getElementById("invoiceCard").scrollIntoView({ behavior: 'smooth' });

            } catch (e) {
                console.error("Load single bill error:", e);
            }
        }

        document.addEventListener("DOMContentLoaded", () => loadBills());
    </script>

</body>

</html>
