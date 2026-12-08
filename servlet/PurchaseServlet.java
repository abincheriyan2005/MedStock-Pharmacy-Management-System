package servlet;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;

@WebServlet("/purchase")
public class PurchaseServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("application/json;charset=UTF-8");
        response.setHeader("Cache-Control", "no-cache, no-store, must-revalidate");
        PrintWriter out = response.getWriter();

        String action = request.getParameter("action");

        try (Connection con = DatabaseConnection.getConnection()) {

            // Provide dropdown options: suppliers and medicines
            if ("form_data".equalsIgnoreCase(action)) {
                StringBuilder suppliersJson = new StringBuilder("[");
                try (PreparedStatement ps = con.prepareStatement("SELECT supplier_id, supplier_name FROM suppliers ORDER BY supplier_name ASC");
                     ResultSet rs = ps.executeQuery()) {
                    boolean first = true;
                    while (rs.next()) {
                        if (!first) suppliersJson.append(",");
                        suppliersJson.append("{\"id\":").append(rs.getInt("supplier_id"))
                                .append(",\"name\":\"").append(JsonUtil.escape(rs.getString("supplier_name"))).append("\"}");
                        first = false;
                    }
                }
                suppliersJson.append("]");

                StringBuilder medicinesJson = new StringBuilder("[");
                try (PreparedStatement ps = con.prepareStatement(
                        "SELECT medicine_id, medicine_name, purchase_price, stock_quantity FROM medicines ORDER BY medicine_name ASC");
                     ResultSet rs = ps.executeQuery()) {
                    boolean first = true;
                    while (rs.next()) {
                        if (!first) medicinesJson.append(",");
                        medicinesJson.append("{\"id\":").append(rs.getInt("medicine_id"))
                                .append(",\"name\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\"")
                                .append(",\"purchasePrice\":").append(rs.getDouble("purchase_price"))
                                .append(",\"stock\":").append(rs.getInt("stock_quantity")).append("}");
                        first = false;
                    }
                }
                medicinesJson.append("]");

                out.write("{\"suppliers\":" + suppliersJson.toString() + ",\"medicines\":" + medicinesJson.toString() + "}");
                return;
            }

            // List purchases with supplier name and items
            String sql = "SELECT p.purchase_id, p.purchase_date, p.total_amount, s.supplier_name, " +
                    "COALESCE((SELECT m.medicine_name FROM purchase_items pi JOIN medicines m ON pi.medicine_id = m.medicine_id WHERE pi.purchase_id = p.purchase_id LIMIT 1), 'N/A') AS medicine_name, " +
                    "COALESCE((SELECT SUM(pi.quantity) FROM purchase_items pi WHERE pi.purchase_id = p.purchase_id), 0) AS total_qty, " +
                    "COALESCE((SELECT AVG(pi.unit_price) FROM purchase_items pi WHERE pi.purchase_id = p.purchase_id), 0) AS unit_price " +
                    "FROM purchases p " +
                    "JOIN suppliers s ON p.supplier_id = s.supplier_id " +
                    "ORDER BY p.purchase_id DESC";

            try (PreparedStatement ps = con.prepareStatement(sql);
                 ResultSet rs = ps.executeQuery()) {
                StringBuilder sb = new StringBuilder("[");
                boolean first = true;
                while (rs.next()) {
                    if (!first) sb.append(",");
                    sb.append("{")
                            .append("\"id\":").append(rs.getInt("purchase_id")).append(",")
                            .append("\"supplier\":\"").append(JsonUtil.escape(rs.getString("supplier_name"))).append("\",")
                            .append("\"medicine\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                            .append("\"quantity\":").append(rs.getInt("total_qty")).append(",")
                            .append("\"price\":").append(rs.getDouble("unit_price")).append(",")
                            .append("\"total\":").append(rs.getDouble("total_amount")).append(",")
                            .append("\"date\":\"").append(rs.getString("purchase_date")).append("\"")
                            .append("}");
                    first = false;
                }
                sb.append("]");
                out.write(sb.toString());
            }

        } catch (SQLException e) {
            getServletContext().log("Purchase list error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"error\": \"Database error loading purchases: " + JsonUtil.escape(e.getMessage()) + "\"}");
        }
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        request.setCharacterEncoding("UTF-8");
        response.setContentType("application/json;charset=UTF-8");
        PrintWriter out = response.getWriter();

        String supplierIdStr = request.getParameter("supplierId");
        String medicineIdStr = request.getParameter("medicineId");
        String quantityStr = request.getParameter("quantity");
        String priceStr = request.getParameter("price");
        String purchaseDateStr = request.getParameter("purchaseDate");

        // Validation
        if (supplierIdStr == null || medicineIdStr == null || quantityStr == null || priceStr == null ||
            supplierIdStr.trim().isEmpty() || medicineIdStr.trim().isEmpty() || quantityStr.trim().isEmpty() || priceStr.trim().isEmpty()) {
            response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
            out.write("{\"success\": false, \"message\": \"All fields (Supplier, Medicine, Quantity, Price) are required.\"}");
            return;
        }

        int supplierId;
        int medicineId;
        int quantity;
        double price;

        try {
            supplierId = Integer.parseInt(supplierIdStr.trim());
            medicineId = Integer.parseInt(medicineIdStr.trim());
            quantity = Integer.parseInt(quantityStr.trim());
            price = Double.parseDouble(priceStr.trim());
        } catch (NumberFormatException e) {
            response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
            out.write("{\"success\": false, \"message\": \"Quantity and price must be valid numeric values.\"}");
            return;
        }

        if (quantity <= 0) {
            response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
            out.write("{\"success\": false, \"message\": \"Quantity must be greater than zero.\"}");
            return;
        }

        if (price < 0) {
            response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
            out.write("{\"success\": false, \"message\": \"Purchase price cannot be negative.\"}");
            return;
        }

        Date purchaseDate;
        try {
            if (purchaseDateStr != null && !purchaseDateStr.trim().isEmpty()) {
                purchaseDate = Date.valueOf(purchaseDateStr.trim());
            } else {
                purchaseDate = new Date(System.currentTimeMillis());
            }
        } catch (IllegalArgumentException e) {
            response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
            out.write("{\"success\": false, \"message\": \"Invalid date format. Expected YYYY-MM-DD.\"}");
            return;
        }

        // Server-side calculation of total
        double total = quantity * price;

        Connection con = null;
        try {
            con = DatabaseConnection.getConnection();
            con.setAutoCommit(false); // Begin Transaction

            // 1. Verify supplier exists
            try (PreparedStatement checkSup = con.prepareStatement("SELECT supplier_id FROM suppliers WHERE supplier_id = ?")) {
                checkSup.setInt(1, supplierId);
                try (ResultSet rs = checkSup.executeQuery()) {
                    if (!rs.next()) {
                        con.rollback();
                        response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                        out.write("{\"success\": false, \"message\": \"Selected supplier does not exist.\"}");
                        return;
                    }
                }
            }

            // 2. Verify medicine exists
            try (PreparedStatement checkMed = con.prepareStatement("SELECT medicine_id FROM medicines WHERE medicine_id = ?")) {
                checkMed.setInt(1, medicineId);
                try (ResultSet rs = checkMed.executeQuery()) {
                    if (!rs.next()) {
                        con.rollback();
                        response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                        out.write("{\"success\": false, \"message\": \"Selected medicine does not exist.\"}");
                        return;
                    }
                }
            }

            // 3. Insert purchase record
            int purchaseId;
            String insertPurchaseSql = "INSERT INTO purchases (supplier_id, purchase_date, total_amount) VALUES (?, ?, ?)";
            try (PreparedStatement ps = con.prepareStatement(insertPurchaseSql, Statement.RETURN_GENERATED_KEYS)) {
                ps.setInt(1, supplierId);
                ps.setDate(2, purchaseDate);
                ps.setDouble(3, total);
                ps.executeUpdate();

                try (ResultSet keys = ps.getGeneratedKeys()) {
                    if (keys.next()) {
                        purchaseId = keys.getInt(1);
                    } else {
                        throw new SQLException("Failed to retrieve generated purchase ID.");
                    }
                }
            }

            // 4. Insert purchase item
            String insertItemSql = "INSERT INTO purchase_items (purchase_id, medicine_id, quantity, unit_price, subtotal) VALUES (?, ?, ?, ?, ?)";
            try (PreparedStatement ps = con.prepareStatement(insertItemSql)) {
                ps.setInt(1, purchaseId);
                ps.setInt(2, medicineId);
                ps.setInt(3, quantity);
                ps.setDouble(4, price);
                ps.setDouble(5, total);
                ps.executeUpdate();
            }

            // 5. Update medicine stock: stock_quantity = stock_quantity + quantity
            String updateStockSql = "UPDATE medicines SET stock_quantity = stock_quantity + ? WHERE medicine_id = ?";
            try (PreparedStatement ps = con.prepareStatement(updateStockSql)) {
                ps.setInt(1, quantity);
                ps.setInt(2, medicineId);
                ps.executeUpdate();
            }

            con.commit(); // Transaction Successful

            out.write("{\"success\": true, \"message\": \"Purchase recorded successfully.\", \"purchaseId\": " + purchaseId + "}");

        } catch (SQLException e) {
            if (con != null) {
                try {
                    con.rollback();
                } catch (SQLException rb) {
                    getServletContext().log("Purchase rollback failed: " + rb.getMessage(), rb);
                }
            }
            getServletContext().log("Purchase recording error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"success\": false, \"message\": \"Database transaction error: " + JsonUtil.escape(e.getMessage()) + "\"}");
        } finally {
            if (con != null) {
                try {
                    con.setAutoCommit(true);
                    con.close();
                } catch (SQLException ex) {
                    // Ignore
                }
            }
        }
    }
}
