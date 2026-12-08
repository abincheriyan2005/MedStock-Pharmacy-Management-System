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
    <title>MedStock - Purchase Management</title>
    <link rel="stylesheet" href="css/style.css">
    <style>
        .form-grid {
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
        .total-display {
            background: #f1edff;
            border: 2px dashed #6c4df6;
            border-radius: 10px;
            padding: 12px;
            text-align: center;
            font-size: 16px;
            font-weight: bold;
            color: #35247d;
        }
        @media (max-width: 900px) { .form-grid { grid-template-columns: repeat(2, 1fr); } }
        @media (max-width: 600px) { .form-grid { grid-template-columns: 1fr; } }
    </style>
</head>

<body>

    <!-- SIDEBAR -->
    <div class="sidebar">
        <h2>MEDSTOCK</h2>
        <a href="dashboard.jsp">Dashboard</a>
        <a href="medicine.jsp">Medicines</a>
        <a href="supplier.jsp">Suppliers</a>
        <a href="purchase.jsp" class="active">Purchases</a>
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
            <h1>Purchase Management</h1>
            <span>Welcome, <%= loggedUser %> (<%= userRole %>)</span>
        </div>

        <div id="alertBox" class="alert-bar"></div>

        <!-- RECORD PURCHASE FORM -->
        <div class="form-box">
            <h2>Record Inward Stock Purchase</h2>
            <p style="color: #666; margin-bottom: 20px; font-size: 14px;">
                Adding a purchase automatically increases the available inventory in MySQL transactionally.
            </p>

            <form id="purchaseForm" onsubmit="event.preventDefault(); recordPurchase();">
                <div class="form-grid">
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Select Supplier *</label>
                        <select id="supplierSelect" required style="width:100%; height:50px; border:2px solid #e1e4f2; border-radius:10px; padding:0 12px;">
                            <option value="">-- Choose Supplier --</option>
                        </select>
                    </div>

                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Select Medicine *</label>
                        <select id="medicineSelect" onchange="onMedicineSelected()" required style="width:100%; height:50px; border:2px solid #e1e4f2; border-radius:10px; padding:0 12px;">
                            <option value="">-- Choose Medicine --</option>
                        </select>
                    </div>

                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Quantity Purchased *</label>
                        <input type="number" id="purchaseQuantity" min="1" placeholder="e.g. 50" oninput="calculateTotal()" required>
                    </div>

                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Unit Purchase Price (₹) *</label>
                        <input type="number" id="purchasePrice" step="0.01" min="0" placeholder="0.00" oninput="calculateTotal()" required>
                    </div>

                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Purchase Date *</label>
                        <input type="date" id="purchaseDate" required>
                    </div>

                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Calculated Total Amount</label>
                        <div class="total-display" id="totalDisplay">₹0.00</div>
                    </div>
                </div>

                <button type="submit" id="recordPurchaseBtn">Record Purchase & Add Stock</button>
            </form>
        </div>

        <!-- PURCHASES TABLE -->
        <div class="table-box">
            <h2>Historical Purchase Records</h2>
            <div style="overflow-x:auto;">
                <table>
                    <thead>
                        <tr>
                            <th>Purchase ID</th>
                            <th>Date</th>
                            <th>Supplier</th>
                            <th>Medicine</th>
                            <th>Quantity</th>
                            <th>Unit Price</th>
                            <th>Total Amount</th>
                        </tr>
                    </thead>
                    <tbody id="purchaseTableBody">
                        <tr><td colspan="7" style="text-align:center;">Loading purchase records from MySQL...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

    </div>

    <!-- JAVASCRIPT -->
    <script>
        let availableMedicines = [];

        function escapeHtml(text) {
            if (text === null || text === undefined) return "";
            return String(text)
                .replace(/&/g, "&amp;")
                .replace(/</g, "&lt;")
                .replace(/>/g, "&gt;")
                .replace(/"/g, "&quot;")
                .replace(/'/g, "&#039;");
        }

        function showAlert(msg, isSuccess) {
            if (isSuccess === undefined) isSuccess = true;
            const box = document.getElementById("alertBox");
            box.textContent = msg;
            box.className = "alert-bar " + (isSuccess ? "alert-success" : "alert-error");
            box.style.display = "block";
            window.scrollTo({ top: 0, behavior: 'smooth' });
            setTimeout(function() { box.style.display = "none"; }, 5000);
        }

        async function loadFormData() {
            try {
                const res = await fetch("purchase?action=form_data", { headers: { "Accept": "application/json" } });
                if (res.status === 401) {
                    window.location.href = "login.html?error=SessionExpired";
                    return;
                }
                const data = await res.json();

                // Populate suppliers
                const supSelect = document.getElementById("supplierSelect");
                supSelect.innerHTML = '<option value="">-- Choose Supplier --</option>';
                if (data.suppliers) {
                    data.suppliers.forEach(function(s) {
                        const opt = document.createElement("option");
                        opt.value = s.id;
                        opt.textContent = s.name + " (#" + s.id + ")";
                        supSelect.appendChild(opt);
                    });
                }

                // Populate medicines
                const medSelect = document.getElementById("medicineSelect");
                medSelect.innerHTML = '<option value="">-- Choose Medicine --</option>';
                availableMedicines = data.medicines || [];
                availableMedicines.forEach(function(m) {
                    const opt = document.createElement("option");
                    opt.value = m.id;
                    opt.textContent = m.name + " (Current Stock: " + m.stock + ")";
                    medSelect.appendChild(opt);
                });

            } catch (e) {
                console.error("Error loading purchase options:", e);
            }
        }

        function onMedicineSelected() {
            const medId = document.getElementById("medicineSelect").value;
            const med = availableMedicines.find(function(m) { return String(m.id) === String(medId); });
            if (med && med.purchasePrice > 0) {
                document.getElementById("purchasePrice").value = med.purchasePrice;
            }
            calculateTotal();
        }

        function calculateTotal() {
            const qty = parseFloat(document.getElementById("purchaseQuantity").value) || 0;
            const price = parseFloat(document.getElementById("purchasePrice").value) || 0;
            const total = qty * price;
            document.getElementById("totalDisplay").textContent = "₹" + total.toFixed(2);
        }

        async function loadPurchases() {
            try {
                const res = await fetch("purchase", { headers: { "Accept": "application/json" } });
                if (res.status === 401) {
                    window.location.href = "login.html?error=SessionExpired";
                    return;
                }
                const list = await res.json();
                renderTable(list);
            } catch (e) {
                console.error("Error loading purchases:", e);
                document.getElementById("purchaseTableBody").innerHTML =
                    '<tr><td colspan="7" style="text-align:center;color:red;">Error loading purchase records.</td></tr>';
            }
        }

        function renderTable(list) {
            const tbody = document.getElementById("purchaseTableBody");
            if (!list || list.length === 0) {
                tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;">No purchases recorded yet.</td></tr>';
                return;
            }

            tbody.innerHTML = "";
            list.forEach(function(p) {
                const tr = document.createElement("tr");
                const priceFormatted = Number(p.price || 0).toFixed(2);
                const totalFormatted = Number(p.total || 0).toFixed(2);

                tr.innerHTML = '<td><strong>#' + p.id + '</strong></td>' +
                               '<td>' + (p.date || "-") + '</td>' +
                               '<td><strong>' + escapeHtml(p.supplier) + '</strong></td>' +
                               '<td>' + escapeHtml(p.medicine) + '</td>' +
                               '<td><strong>' + p.quantity + '</strong></td>' +
                               '<td>₹' + priceFormatted + '</td>' +
                               '<td><strong style="color:#2e7d32;">₹' + totalFormatted + '</strong></td>';
                tbody.appendChild(tr);
            });
        }

        async function recordPurchase() {
            const supplierId = document.getElementById("supplierSelect").value;
            const medicineId = document.getElementById("medicineSelect").value;
            const quantity = document.getElementById("purchaseQuantity").value;
            const price = document.getElementById("purchasePrice").value;
            const purchaseDate = document.getElementById("purchaseDate").value;

            const params = new URLSearchParams();
            params.append("supplierId", supplierId);
            params.append("medicineId", medicineId);
            params.append("quantity", quantity);
            params.append("price", price);
            params.append("purchaseDate", purchaseDate);

            try {
                const res = await fetch("purchase", {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: params.toString()
                });
                const result = await res.json();
                if (result.success) {
                    showAlert(result.message, true);
                    document.getElementById("purchaseForm").reset();
                    document.getElementById("purchaseDate").value = new Date().toISOString().split("T")[0];
                    document.getElementById("totalDisplay").textContent = "₹0.00";
                    loadPurchases();
                    loadFormData();
                } else {
                    showAlert(result.message, false);
                }
            } catch (e) {
                showAlert("Error recording purchase: " + e.message, false);
            }
        }

        document.addEventListener("DOMContentLoaded", function() {
            document.getElementById("purchaseDate").value = new Date().toISOString().split("T")[0];
            loadFormData();
            loadPurchases();
        });
    </script>

</body>

</html>
