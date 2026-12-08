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
    <title>MedStock - Medicine Management</title>
    <link rel="stylesheet" href="css/style.css">
    <style>
        .form-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 15px;
            margin-bottom: 20px;
        }
        .form-grid input, .form-grid select {
            width: 100%;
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
        .search-bar {
            display: flex;
            gap: 12px;
            margin-bottom: 20px;
        }
        .search-bar input {
            flex: 1;
            max-width: 400px;
        }
        .sidebar a.active {
            background: rgba(255, 255, 255, 0.28);
            color: #ffffff;
            font-weight: bold;
        }
        .btn-secondary {
            background: #64748b !important;
        }
        .btn-danger {
            background: #dc2626 !important;
            padding: 6px 12px !important;
            font-size: 13px !important;
        }
        .btn-edit {
            background: #2563eb !important;
            padding: 6px 12px !important;
            font-size: 13px !important;
            margin-right: 5px;
        }
        @media (max-width: 1000px) {
            .form-grid { grid-template-columns: repeat(2, 1fr); }
        }
        @media (max-width: 600px) {
            .form-grid { grid-template-columns: 1fr; }
        }
    </style>
</head>

<body>

    <!-- SIDEBAR -->
    <div class="sidebar">
        <h2>MEDSTOCK</h2>
        <a href="dashboard.jsp">Dashboard</a>
        <a href="medicine.jsp" class="active">Medicines</a>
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
            <h1>Medicine Management</h1>
            <span>Welcome, <%= loggedUser %> (<%= userRole %>)</span>
        </div>

        <div id="alertBox" class="alert-bar"></div>

        <!-- ADD / EDIT FORM -->
        <div class="form-box">
            <h2 id="formTitle">Add New Medicine</h2>
            <form id="medicineForm" onsubmit="event.preventDefault(); saveMedicine();">
                <input type="hidden" id="editId" value="">

                <div class="form-grid">
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Medicine Name *</label>
                        <input type="text" id="medicineName" placeholder="e.g. Paracetamol 500mg" required>
                    </div>
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Category</label>
                        <input type="text" id="category" placeholder="e.g. Tablet, Syrup">
                    </div>
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Batch No.</label>
                        <input type="text" id="batchNo" placeholder="e.g. BATCH-2026-A">
                    </div>
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Manufacturer</label>
                        <input type="text" id="manufacturer" placeholder="e.g. ABC Pharma">
                    </div>
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Purchase Price (₹) *</label>
                        <input type="number" id="purchasePrice" step="0.01" min="0" placeholder="0.00" required>
                    </div>
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Selling Price (₹) *</label>
                        <input type="number" id="sellingPrice" step="0.01" min="0" placeholder="0.00" required>
                    </div>
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Stock Quantity *</label>
                        <input type="number" id="quantity" min="0" placeholder="0" required>
                    </div>
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Expiry Date *</label>
                        <input type="date" id="expiryDate" required>
                    </div>
                </div>

                <div style="display: flex; gap: 10px;">
                    <button type="submit" id="saveBtn">Save Medicine</button>
                    <button type="button" id="cancelEditBtn" class="btn-secondary" style="display:none;" onclick="cancelEdit()">Cancel</button>
                </div>
            </form>
        </div>

        <!-- SEARCH AND TABLE -->
        <div class="table-box">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px; flex-wrap: wrap;">
                <h2>Medicine Catalog</h2>
                <div class="search-bar" style="margin-bottom:0;">
                    <input type="text" id="searchInput" placeholder="Search by name, category, batch..." oninput="searchMedicines()">
                </div>
            </div>

            <div style="overflow-x:auto;">
                <table>
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Medicine Name</th>
                            <th>Category</th>
                            <th>Batch</th>
                            <th>Manufacturer</th>
                            <th>Purchase (₹)</th>
                            <th>Selling (₹)</th>
                            <th>Stock</th>
                            <th>Expiry</th>
                            <th>Status</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody id="medicineTableBody">
                        <tr><td colspan="11" style="text-align:center;">Loading medicines from MySQL...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

    </div>

    <!-- JAVASCRIPT -->
    <script>
        let medicinesList = [];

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

        async function loadMedicines(search) {
            if (!search) search = "";
            try {
                let url = "medicine";
                if (search.trim()) {
                    url += "?search=" + encodeURIComponent(search.trim());
                }
                const res = await fetch(url, { headers: { "Accept": "application/json" } });
                if (res.status === 401) {
                    window.location.href = "login.html?error=SessionExpired";
                    return;
                }
                medicinesList = await res.json();
                renderTable(medicinesList);
            } catch (e) {
                console.error("Load medicines error:", e);
                document.getElementById("medicineTableBody").innerHTML =
                    '<tr><td colspan="11" style="text-align:center;color:red;">Error loading medicine data.</td></tr>';
            }
        }

        function renderTable(list) {
            const tbody = document.getElementById("medicineTableBody");
            if (!list || list.length === 0) {
                tbody.innerHTML = '<tr><td colspan="11" style="text-align:center;">No medicines found.</td></tr>';
                return;
            }

            tbody.innerHTML = "";
            list.forEach(function(m) {
                const tr = document.createElement("tr");
                let statusBadge = '<span class="status available">Available</span>';
                if (m.status === "Low Stock") {
                    statusBadge = '<span class="status low">Low Stock</span>';
                } else if (m.status === "Expired") {
                    statusBadge = '<span class="status expired">Expired</span>';
                }

                const nameText = m.name ? escapeHtml(m.name) : "-";
                const catText = m.category ? escapeHtml(m.category) : "-";
                const batchText = m.batchNo ? escapeHtml(m.batchNo) : "-";
                const manText = m.manufacturer ? escapeHtml(m.manufacturer) : "-";
                const pPrice = Number(m.purchasePrice || 0).toFixed(2);
                const sPrice = Number(m.sellingPrice || 0).toFixed(2);
                const qtyText = (m.quantity !== undefined) ? m.quantity : 0;
                const expText = m.expiry ? escapeHtml(m.expiry) : "-";

                tr.innerHTML = '<td><strong>#' + m.id + '</strong></td>' +
                               '<td><strong>' + nameText + '</strong></td>' +
                               '<td>' + catText + '</td>' +
                               '<td><code>' + batchText + '</code></td>' +
                               '<td>' + manText + '</td>' +
                               '<td>₹' + pPrice + '</td>' +
                               '<td><strong>₹' + sPrice + '</strong></td>' +
                               '<td><strong>' + qtyText + '</strong></td>' +
                               '<td>' + expText + '</td>' +
                               '<td>' + statusBadge + '</td>' +
                               '<td>' +
                                   '<button class="btn-edit" onclick="startEdit(' + m.id + ')">Edit</button>' +
                                   '<button class="btn-danger" onclick="deleteMedicine(' + m.id + ')">Delete</button>' +
                               '</td>';
                tbody.appendChild(tr);
            });
        }

        function searchMedicines() {
            const query = document.getElementById("searchInput").value;
            loadMedicines(query);
        }

        function startEdit(id) {
            const m = medicinesList.find(function(x) { return x.id === id; });
            if (!m) return;

            document.getElementById("editId").value = m.id;
            document.getElementById("medicineName").value = m.name;
            document.getElementById("category").value = m.category || "";
            document.getElementById("batchNo").value = m.batchNo || "";
            document.getElementById("manufacturer").value = m.manufacturer || "";
            document.getElementById("purchasePrice").value = m.purchasePrice;
            document.getElementById("sellingPrice").value = m.sellingPrice;
            document.getElementById("quantity").value = m.quantity;
            document.getElementById("expiryDate").value = m.expiry || "";

            document.getElementById("formTitle").textContent = "Edit Medicine (#" + m.id + ")";
            document.getElementById("saveBtn").textContent = "Update Medicine";
            document.getElementById("cancelEditBtn").style.display = "inline-block";
            window.scrollTo({ top: 0, behavior: 'smooth' });
        }

        function cancelEdit() {
            document.getElementById("editId").value = "";
            document.getElementById("medicineForm").reset();
            document.getElementById("formTitle").textContent = "Add New Medicine";
            document.getElementById("saveBtn").textContent = "Save Medicine";
            document.getElementById("cancelEditBtn").style.display = "none";
        }

        async function saveMedicine() {
            const editId = document.getElementById("editId").value;
            const isEdit = editId && editId.trim().length > 0;

            const params = new URLSearchParams();
            params.append("action", isEdit ? "edit" : "add");
            if (isEdit) params.append("id", editId);
            params.append("name", document.getElementById("medicineName").value);
            params.append("category", document.getElementById("category").value);
            params.append("batchNo", document.getElementById("batchNo").value);
            params.append("manufacturer", document.getElementById("manufacturer").value);
            params.append("purchasePrice", document.getElementById("purchasePrice").value);
            params.append("sellingPrice", document.getElementById("sellingPrice").value);
            params.append("quantity", document.getElementById("quantity").value);
            params.append("expiryDate", document.getElementById("expiryDate").value);

            try {
                const res = await fetch("medicine", {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: params.toString()
                });
                const result = await res.json();
                if (result.success) {
                    showAlert(result.message, true);
                    cancelEdit();
                    loadMedicines();
                } else {
                    showAlert(result.message, false);
                }
            } catch (e) {
                showAlert("Error saving medicine: " + e.message, false);
            }
        }

        async function deleteMedicine(id) {
            if (!confirm("Are you sure you want to delete Medicine #" + id + "?")) {
                return;
            }

            const params = new URLSearchParams();
            params.append("action", "delete");
            params.append("id", id);

            try {
                const res = await fetch("medicine", {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: params.toString()
                });
                const result = await res.json();
                if (result.success) {
                    showAlert(result.message, true);
                    loadMedicines();
                } else {
                    showAlert(result.message, false);
                }
            } catch (e) {
                showAlert("Delete failed: " + e.message, false);
            }
        }

        document.addEventListener("DOMContentLoaded", function() {
            loadMedicines();
        });
    </script>

</body>

</html>
