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
    <title>MedStock - Sales Management</title>
    <link rel="stylesheet" href="css/style.css">
    <style>
        .medicine-search {
            position: relative;
            width: 100%;
        }
        .suggestions {
            position: absolute;
            top: 100%;
            left: 0;
            right: 0;
            background: white;
            border: 1px solid #ddd;
            border-radius: 10px;
            margin-top: 5px;
            max-height: 220px;
            overflow-y: auto;
            z-index: 1000;
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.12);
        }
        .suggestion-item {
            padding: 12px 15px;
            cursor: pointer;
            border-bottom: 1px solid #eee;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .suggestion-item:hover {
            background: #f1edff;
        }
        .suggestion-name {
            font-weight: 600;
            color: #35247d;
        }
        .suggestion-stock {
            font-size: 13px;
            color: #059669;
            font-weight: 600;
        }
        .selected-badge {
            margin-top: 6px;
            font-size: 13px;
            color: #15803d;
            font-weight: 600;
        }
        .sales-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-bottom: 20px;
        }
        .alert-bar {
            padding: 12px 16px;
            border-radius: 10px;
            margin-bottom: 20px;
            display: none;
            font-weight: 500;
        }
        .alert-success { background: #dcfce7; color: #166534; border: 1px solid #86efac; }
        .alert-error { background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; }
        .sidebar a.active {
            background: rgba(255, 255, 255, 0.28);
            color: #ffffff;
            font-weight: bold;
        }
        .btn-bill {
            background: #0284c7 !important;
            padding: 6px 12px !important;
            font-size: 13px !important;
            text-decoration: none;
            color: white;
            border-radius: 6px;
            display: inline-block;
        }
        @media (max-width: 900px) { .sales-grid { grid-template-columns: repeat(2, 1fr); } }
        @media (max-width: 600px) { .sales-grid { grid-template-columns: 1fr; } }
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
        <a href="sales.jsp" class="active">Sales</a>
        <a href="billing.jsp">Billing</a>
        <a href="expiry.jsp">Expiry</a>
        <a href="reports.jsp">Reports</a>
        <a href="logout">Logout</a>
    </div>

    <!-- MAIN CONTENT -->
    <div class="main-content">

        <!-- TOP BAR -->
        <div class="top-bar">
            <h1>Sales Management</h1>
            <span>Welcome, <%= loggedUser %> (<%= userRole %>)</span>
        </div>

        <div id="alertBox" class="alert-bar"></div>

        <!-- RECORD SALE FORM -->
        <div class="form-box">
            <h2>Record Customer Sale & Generate Invoice</h2>
            <p style="color: #666; margin-bottom: 20px; font-size: 14px;">
                Selecting a medicine checks live inventory. Completing a sale automatically reduces stock and creates an invoice.
            </p>

            <form id="salesForm" onsubmit="event.preventDefault(); submitSale();">
                <input type="hidden" id="selectedMedicineId" value="">
                <input type="hidden" id="availableStock" value="0">

                <div class="sales-grid">

                    <!-- MEDICINE SEARCH -->
                    <div class="medicine-search">
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Medicine Name (Type to search) *</label>
                        <input type="text" id="medicineInput" placeholder="Start typing medicine name..." autocomplete="off" oninput="searchMedicine()" required>
                        <div id="medicineSuggestions" class="suggestions" style="display:none;"></div>
                        <div id="selectedBadge" class="selected-badge"></div>
                    </div>

                    <!-- CUSTOMER NAME -->
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Customer Name / Patient *</label>
                        <input type="text" id="customerName" placeholder="e.g. John Doe" required>
                    </div>

                    <!-- QUANTITY -->
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Quantity to Sell *</label>
                        <input type="number" id="saleQuantity" min="1" placeholder="1" oninput="calculateTotal()" required>
                    </div>

                    <!-- SELLING PRICE -->
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Unit Selling Price (₹) *</label>
                        <input type="number" id="sellingPrice" step="0.01" min="0" placeholder="0.00" oninput="calculateTotal()" required>
                    </div>

                    <!-- PAYMENT METHOD -->
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Payment Method *</label>
                        <select id="paymentMethod" style="width:100%; height:50px; border:2px solid #e1e4f2; border-radius:10px; padding:0 12px;">
                            <option value="Cash">Cash</option>
                            <option value="Card">Credit / Debit Card</option>
                            <option value="UPI">UPI / QR Code</option>
                        </select>
                    </div>

                    <!-- SALE DATE -->
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Sale Date *</label>
                        <input type="date" id="saleDate" required>
                    </div>

                </div>

                <!-- TOTAL BANNER -->
                <div style="background:#f1edff; border:2px dashed #6c4df6; border-radius:12px; padding:15px; margin-bottom:20px; display:flex; justify-content:space-between; align-items:center;">
                    <div>
                        <strong style="color:#35247d; font-size:16px;">Total Bill Amount:</strong>
                        <span id="stockWarningText" style="margin-left: 15px; font-size: 13px; color: #b45309; font-weight: 600;"></span>
                    </div>
                    <div id="grandTotal" style="font-size:24px; font-weight:bold; color:#25205f;">₹0.00</div>
                </div>

                <button type="submit" id="recordSaleBtn">Record Sale & Issue Bill</button>
            </form>
        </div>

        <!-- RECENT SALES TABLE -->
        <div class="table-box">
            <h2>Recent Sales Records</h2>
            <div style="overflow-x:auto;">
                <table>
                    <thead>
                        <tr>
                            <th>Sale ID</th>
                            <th>Date</th>
                            <th>Customer</th>
                            <th>Medicine</th>
                            <th>Quantity</th>
                            <th>Unit Price</th>
                            <th>Total</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody id="salesTableBody">
                        <tr><td colspan="8" style="text-align:center;">Loading sales records from MySQL...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

    </div>

    <!-- JAVASCRIPT -->
    <script>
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

        function showAlert(msg, isSuccess = true) {
            const box = document.getElementById("alertBox");
            box.textContent = msg;
            box.className = "alert-bar " + (isSuccess ? "alert-success" : "alert-error");
            box.style.display = "block";
            window.scrollTo({ top: 0, behavior: 'smooth' });
            setTimeout(() => { box.style.display = "none"; }, 5000);
        }

        async function searchMedicine() {
            const input = document.getElementById("medicineInput");
            const box = document.getElementById("medicineSuggestions");
            const query = input.value.trim();

            if (!query) {
                box.style.display = "none";
                return;
            }

            try {
                const res = await fetch("sales?action=search&query=" + encodeURIComponent(query));
                if (res.status === 401) {
                    window.location.href = "login.html?error=SessionExpired";
                    return;
                }
                const matches = await res.json();
                box.innerHTML = "";

                if (!matches || matches.length === 0) {
                    box.innerHTML = '<div style="padding:12px; color:#c62828;">No medicine found matching query.</div>';
                    box.style.display = "block";
                    return;
                }

                matches.forEach(m => {
                    const item = document.createElement("div");
                    item.className = "suggestion-item";
                    item.innerHTML = 
                        '<div>' +
                            '<span class="suggestion-name">' + escapeHtml(m.name) + '</span>' +
                            '<div style="font-size:12px; color:#777;">Expiry: ' + escapeHtml(m.expiry || "N/A") + '</div>' +
                        '</div>' +
                        '<div style="text-align:right;">' +
                            '<span class="suggestion-stock">Stock: ' + escapeHtml(m.quantity) + '</span>' +
                            '<div style="font-size:12px; font-weight:bold; color:#35247d;">₹' + Number(m.price).toFixed(2) + '</div>' +
                        '</div>';
                    item.addEventListener("click", () => {
                        selectMedicine(m);
                    });
                    box.appendChild(item);
                });
                box.style.display = "block";

            } catch (e) {
                console.error("Search error:", e);
            }
        }

        function selectMedicine(m) {
            document.getElementById("medicineInput").value = m.name;
            document.getElementById("selectedMedicineId").value = m.id;
            document.getElementById("availableStock").value = m.quantity;
            document.getElementById("sellingPrice").value = m.price;
            document.getElementById("medicineSuggestions").style.display = "none";

            document.getElementById("selectedBadge").textContent =
                "✓ Selected: " + m.name + " | Available in Stock: " + m.quantity + " units";

            if (m.quantity <= 0) {
                document.getElementById("stockWarningText").textContent = "⚠️ Out of stock!";
            } else {
                document.getElementById("stockWarningText").textContent = "";
            }

            calculateTotal();
        }

        function calculateTotal() {
            const qty = parseInt(document.getElementById("saleQuantity").value) || 0;
            const price = parseFloat(document.getElementById("sellingPrice").value) || 0;
            const stock = parseInt(document.getElementById("availableStock").value) || 0;

            const total = qty * price;
            document.getElementById("grandTotal").textContent = "₹" + total.toFixed(2);

            const warn = document.getElementById("stockWarningText");
            if (qty > stock && stock > 0) {
                warn.textContent = "⚠️ Quantity requested (" + qty + ") exceeds available stock (" + stock + ")!";
                warn.style.color = "#dc2626";
            } else if (stock === 0 && document.getElementById("selectedMedicineId").value) {
                warn.textContent = "⚠️ Selected medicine has 0 units in stock.";
                warn.style.color = "#dc2626";
            } else {
                warn.textContent = "";
            }
        }

        // Close suggestions on outside click
        document.addEventListener("click", (e) => {
            const container = document.querySelector(".medicine-search");
            if (container && !container.contains(e.target)) {
                document.getElementById("medicineSuggestions").style.display = "none";
            }
        });

        async function loadSales() {
            try {
                const res = await fetch("sales", { headers: { "Accept": "application/json" } });
                if (res.status === 401) {
                    window.location.href = "login.html?error=SessionExpired";
                    return;
                }
                const list = await res.json();
                renderTable(list);
            } catch (e) {
                console.error("Load sales error:", e);
                document.getElementById("salesTableBody").innerHTML =
                    '<tr><td colspan="8" style="text-align:center;color:red;">Error loading sales records.</td></tr>';
            }
        }

        function renderTable(list) {
            const tbody = document.getElementById("salesTableBody");
            if (!list || list.length === 0) {
                tbody.innerHTML = '<tr><td colspan="8" style="text-align:center;">No sales recorded yet.</td></tr>';
                return;
            }

            tbody.innerHTML = "";
            list.forEach(s => {
                const tr = document.createElement("tr");
                const dateVal = s.date ? s.date.split(" ")[0] : "-";
                tr.innerHTML = 
                    '<td><strong>#' + escapeHtml(s.id) + '</strong></td>' +
                    '<td>' + escapeHtml(dateVal) + '</td>' +
                    '<td><strong>' + escapeHtml(s.customer) + '</strong></td>' +
                    '<td>' + escapeHtml(s.medicineName) + '</td>' +
                    '<td><strong>' + escapeHtml(s.quantity) + '</strong></td>' +
                    '<td>₹' + Number(s.price).toFixed(2) + '</td>' +
                    '<td><strong style="color:#2e7d32;">₹' + Number(s.total).toFixed(2) + '</strong></td>' +
                    '<td>' +
                        '<a href="billing.jsp?saleId=' + encodeURIComponent(s.id) + '" class="btn-bill">📄 View Bill</a>' +
                    '</td>';
                tbody.appendChild(tr);
            });
        }

        async function submitSale() {
            const medicineId = document.getElementById("selectedMedicineId").value;
            const customer = document.getElementById("customerName").value;
            const quantity = parseInt(document.getElementById("saleQuantity").value) || 0;
            const price = document.getElementById("sellingPrice").value;
            const saleDate = document.getElementById("saleDate").value;
            const paymentMethod = document.getElementById("paymentMethod").value;
            const availableStock = parseInt(document.getElementById("availableStock").value) || 0;

            if (!medicineId) {
                showAlert("Please select a valid medicine from the autocomplete suggestions.", false);
                return;
            }

            if (quantity > availableStock) {
                showAlert("Cannot record sale: Quantity (" + quantity + ") exceeds current available stock (" + availableStock + ").", false);
                return;
            }

            const params = new URLSearchParams();
            params.append("medicineId", medicineId);
            params.append("customer", customer);
            params.append("quantity", quantity);
            params.append("price", price);
            params.append("saleDate", saleDate);
            params.append("paymentMethod", paymentMethod);

            try {
                const res = await fetch("sales", {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: params.toString()
                });
                const result = await res.json();
                if (result.success) {
                    showAlert("Sale #" + result.saleId + " recorded successfully! Remaining stock: " + result.remainingStock + ". An invoice has been generated.", true);
                    document.getElementById("salesForm").reset();
                    document.getElementById("selectedMedicineId").value = "";
                    document.getElementById("availableStock").value = "0";
                    document.getElementById("selectedBadge").textContent = "";
                    document.getElementById("grandTotal").textContent = "₹0.00";
                    document.getElementById("saleDate").value = new Date().toISOString().split("T")[0];
                    loadSales();
                } else {
                    showAlert(result.message, false);
                }
            } catch (e) {
                showAlert("Error submitting sale: " + e.message, false);
            }
        }

        document.addEventListener("DOMContentLoaded", () => {
            document.getElementById("saleDate").value = new Date().toISOString().split("T")[0];
            loadSales();
        });
    </script>

</body>

</html>
