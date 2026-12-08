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
    <title>MedStock - Supplier Management</title>
    <link rel="stylesheet" href="css/style.css">
    <style>
        .form-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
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
        .btn-secondary { background: #64748b !important; }
        .btn-danger { background: #dc2626 !important; padding: 6px 12px !important; font-size: 13px !important; }
        .btn-edit { background: #2563eb !important; padding: 6px 12px !important; font-size: 13px !important; margin-right: 5px; }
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
        <a href="supplier.jsp" class="active">Suppliers</a>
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
            <h1>Supplier Management</h1>
            <span>Welcome, <%= loggedUser %> (<%= userRole %>)</span>
        </div>

        <div id="alertBox" class="alert-bar"></div>

        <!-- ADD / EDIT FORM -->
        <div class="form-box">
            <h2 id="formTitle">Add New Supplier</h2>
            <form id="supplierForm" onsubmit="event.preventDefault(); saveSupplier();">
                <input type="hidden" id="editId" value="">

                <div class="form-grid">
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Supplier / Company Name *</label>
                        <input type="text" id="supplierName" placeholder="e.g. Apex Health Ltd" required>
                    </div>
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Phone Number *</label>
                        <input type="text" id="phone" placeholder="e.g. 9876543210" required>
                    </div>
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Email Address</label>
                        <input type="email" id="email" placeholder="e.g. contact@apexhealth.com">
                    </div>
                    <div>
                        <label style="display:block; margin-bottom:5px; font-weight:600; font-size:13px;">Address / Location</label>
                        <input type="text" id="address" placeholder="e.g. Kozhikode, Kerala">
                    </div>
                </div>

                <div style="display: flex; gap: 10px;">
                    <button type="submit" id="saveBtn">Save Supplier</button>
                    <button type="button" id="cancelEditBtn" class="btn-secondary" style="display:none;" onclick="cancelEdit()">Cancel</button>
                </div>
            </form>
        </div>

        <!-- SEARCH AND TABLE -->
        <div class="table-box">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px; flex-wrap: wrap;">
                <h2>Registered Suppliers List</h2>
                <div style="display: flex; gap: 10px;">
                    <input type="text" id="searchInput" placeholder="Search suppliers..." oninput="searchSuppliers()" style="height:45px; padding:0 12px; border:2px solid #e1e4f2; border-radius:8px;">
                </div>
            </div>

            <div style="overflow-x:auto;">
                <table>
                    <thead>
                        <tr>
                            <th>Supplier ID</th>
                            <th>Company / Supplier Name</th>
                            <th>Phone</th>
                            <th>Email</th>
                            <th>Address</th>
                            <th>Action</th>
                        </tr>
                    </thead>
                    <tbody id="supplierTableBody">
                        <tr><td colspan="6" style="text-align:center;">Loading suppliers from MySQL...</td></tr>
                    </tbody>
                </table>
            </div>
        </div>

    </div>

    <!-- JAVASCRIPT -->
    <script>
        let suppliersList = [];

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

        async function loadSuppliers(search) {
            if (!search) search = "";
            try {
                let url = "supplier";
                if (search.trim()) {
                    url += "?search=" + encodeURIComponent(search.trim());
                }
                const res = await fetch(url, { headers: { "Accept": "application/json" } });
                if (res.status === 401) {
                    window.location.href = "login.html?error=SessionExpired";
                    return;
                }
                suppliersList = await res.json();
                renderTable(suppliersList);
            } catch (e) {
                console.error("Load suppliers error:", e);
                document.getElementById("supplierTableBody").innerHTML =
                    '<tr><td colspan="6" style="text-align:center;color:red;">Error loading supplier records.</td></tr>';
            }
        }

        function renderTable(list) {
            const tbody = document.getElementById("supplierTableBody");
            if (!list || list.length === 0) {
                tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;">No suppliers found.</td></tr>';
                return;
            }

            tbody.innerHTML = "";
            list.forEach(function(s) {
                const tr = document.createElement("tr");

                // Display clickable mailto link if email exists, otherwise "-"
                let emailHtml = "-";
                if (s.email && s.email.trim() !== "") {
                    const cleanEmail = s.email.trim();
                    emailHtml = '<a href="mailto:' + encodeURIComponent(cleanEmail) + '">' + escapeHtml(cleanEmail) + '</a>';
                }

                const phoneText = (s.phone && s.phone.trim() !== "") ? escapeHtml(s.phone.trim()) : "-";
                const addressText = (s.address && s.address.trim() !== "") ? escapeHtml(s.address.trim()) : "-";
                const nameText = s.name ? escapeHtml(s.name) : "-";

                tr.innerHTML = '<td><strong>#' + s.id + '</strong></td>' +
                               '<td><strong>' + nameText + '</strong></td>' +
                               '<td>' + phoneText + '</td>' +
                               '<td>' + emailHtml + '</td>' +
                               '<td>' + addressText + '</td>' +
                               '<td>' +
                                   '<button class="btn-edit" onclick="startEdit(' + s.id + ')">Edit</button>' +
                                   '<button class="btn-danger" onclick="deleteSupplier(' + s.id + ')">Delete</button>' +
                               '</td>';
                tbody.appendChild(tr);
            });
        }

        function searchSuppliers() {
            const q = document.getElementById("searchInput").value;
            loadSuppliers(q);
        }

        function startEdit(id) {
            const s = suppliersList.find(function(x) { return x.id === id; });
            if (!s) return;

            document.getElementById("editId").value = s.id;
            document.getElementById("supplierName").value = s.name;
            document.getElementById("phone").value = s.phone || "";
            document.getElementById("email").value = s.email || "";
            document.getElementById("address").value = s.address || "";

            document.getElementById("formTitle").textContent = "Edit Supplier (#" + s.id + ")";
            document.getElementById("saveBtn").textContent = "Update Supplier";
            document.getElementById("cancelEditBtn").style.display = "inline-block";
            window.scrollTo({ top: 0, behavior: 'smooth' });
        }

        function cancelEdit() {
            document.getElementById("editId").value = "";
            document.getElementById("supplierForm").reset();
            document.getElementById("formTitle").textContent = "Add New Supplier";
            document.getElementById("saveBtn").textContent = "Save Supplier";
            document.getElementById("cancelEditBtn").style.display = "none";
        }

        async function saveSupplier() {
            const editId = document.getElementById("editId").value;
            const isEdit = editId && editId.trim().length > 0;

            const params = new URLSearchParams();
            params.append("action", isEdit ? "edit" : "add");
            if (isEdit) params.append("id", editId);
            params.append("name", document.getElementById("supplierName").value);
            params.append("phone", document.getElementById("phone").value);
            params.append("email", document.getElementById("email").value);
            params.append("address", document.getElementById("address").value);

            try {
                const res = await fetch("supplier", {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: params.toString()
                });
                const result = await res.json();
                if (result.success) {
                    showAlert(result.message, true);
                    cancelEdit();
                    loadSuppliers();
                } else {
                    showAlert(result.message, false);
                }
            } catch (e) {
                showAlert("Error saving supplier: " + e.message, false);
            }
        }

        async function deleteSupplier(id) {
            if (!confirm("Are you sure you want to delete Supplier #" + id + "?")) {
                return;
            }

            const params = new URLSearchParams();
            params.append("action", "delete");
            params.append("id", id);

            try {
                const res = await fetch("supplier", {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: params.toString()
                });
                const result = await res.json();
                if (result.success) {
                    showAlert(result.message, true);
                    loadSuppliers();
                } else {
                    showAlert(result.message, false);
                }
            } catch (e) {
                showAlert("Delete failed: " + e.message, false);
            }
        }

        document.addEventListener("DOMContentLoaded", function() {
            loadSuppliers();
        });
    </script>

</body>

</html>
