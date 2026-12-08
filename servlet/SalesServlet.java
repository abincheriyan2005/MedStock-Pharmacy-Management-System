package servlet;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;

@WebServlet("/sales")
public class SalesServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("application/json;charset=UTF-8");
        response.setHeader("Cache-Control", "no-cache, no-store, must-revalidate");
        PrintWriter out = response.getWriter();

        String action = request.getParameter("action");

        try (Connection con = DatabaseConnection.getConnection()) {

            // Autocomplete medicine search
            if ("search".equalsIgnoreCase(action)) {
                String query = request.getParameter("query");
                if (query == null || query.trim().isEmpty()) {
                    out.write("[]");
                    return;
                }

                String sql = "SELECT medicine_id, medicine_name, selling_price, stock_quantity, expiry_date " +
                        "FROM medicines WHERE medicine_name LIKE ? ORDER BY medicine_name ASC LIMIT 10";

                try (PreparedStatement ps = con.prepareStatement(sql)) {
                    ps.setString(1, "%" + query.trim() + "%");
                    try (ResultSet rs = ps.executeQuery()) {
                        StringBuilder sb = new StringBuilder("[");
                        boolean first = true;
                        while (rs.next()) {
                            if (!first) sb.append(",");
                            sb.append("{")
                                    .append("\"id\":").append(rs.getInt("medicine_id")).append(",")
                                    .append("\"name\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                                    .append("\"price\":").append(rs.getDouble("selling_price")).append(",")
                                    .append("\"quantity\":").append(rs.getInt("stock_quantity")).append(",")
                                    .append("\"expiry\":\"").append(rs.getString("expiry_date") != null ? rs.getString("expiry_date") : "").append("\"")
                                    .append("}");
                            first = false;
                        }
                        sb.append("]");
                        out.write(sb.toString());
                    }
                }
                return;
            }

            // List recorded sales
            String sql = "SELECT s.sale_id, s.sale_date, s.customer_name, s.total_amount, " +
                    "COALESCE((SELECT m.medicine_name FROM sale_items si JOIN medicines m ON si.medicine_id = m.medicine_id WHERE si.sale_id = s.sale_id LIMIT 1), 'Multiple') AS medicine_name, " +
                    "COALESCE((SELECT si.medicine_id FROM sale_items si WHERE si.sale_id = s.sale_id LIMIT 1), 0) AS medicine_id, " +
                    "COALESCE((SELECT SUM(si.quantity) FROM sale_items si WHERE si.sale_id = s.sale_id), 0) AS total_qty, " +
                    "COALESCE((SELECT AVG(si.unit_price) FROM sale_items si WHERE si.sale_id = s.sale_id), 0) AS unit_price " +
                    "FROM sales s " +
                    "ORDER BY s.sale_id DESC";

            try (PreparedStatement ps = con.prepareStatement(sql);
                 ResultSet rs = ps.executeQuery()) {
                StringBuilder sb = new StringBuilder("[");
                boolean first = true;
                while (rs.next()) {
                    if (!first) sb.append(",");
                    sb.append("{")
                            .append("\"id\":").append(rs.getInt("sale_id")).append(",")
                            .append("\"customer\":\"").append(JsonUtil.escape(rs.getString("customer_name"))).append("\",")
                            .append("\"medicineId\":").append(rs.getInt("medicine_id")).append(",")
                            .append("\"medicineName\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                            .append("\"quantity\":").append(rs.getInt("total_qty")).append(",")
                            .append("\"price\":").append(rs.getDouble("unit_price")).append(",")
                            .append("\"total\":").append(rs.getDouble("total_amount")).append(",")
                            .append("\"date\":\"").append(rs.getString("sale_date") != null ? rs.getString("sale_date") : "").append("\"")
                            .append("}");
                    first = false;
                }
                sb.append("]");
                out.write(sb.toString());
            }

        } catch (SQLException e) {
            getServletContext().log("Sales retrieval error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"error\": \"Database error loading sales: " + JsonUtil.escape(e.getMessage()) + "\"}");
        }
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        request.setCharacterEncoding("UTF-8");
        response.setContentType("application/json;charset=UTF-8");
        PrintWriter out = response.getWriter();

        String medicineIdStr = request.getParameter("medicineId");
        String customer = request.getParameter("customer");
        String quantityStr = request.getParameter("quantity");
        String priceStr = request.getParameter("price");
        String saleDateStr = request.getParameter("saleDate");
        String paymentMethod = request.getParameter("paymentMethod");
        if (paymentMethod == null || paymentMethod.trim().isEmpty()) {
            paymentMethod = "Cash";
        }

        // Validation
        if (medicineIdStr == null || customer == null || quantityStr == null || priceStr == null ||
            medicineIdStr.trim().isEmpty() || customer.trim().isEmpty() || quantityStr.trim().isEmpty() || priceStr.trim().isEmpty()) {
            response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
            out.write("{\"success\": false, \"message\": \"Medicine, Customer Name, Quantity, and Price are required.\"}");
            return;
        }

        int medicineId;
        int quantity;
        double price;

        try {
            medicineId = Integer.parseInt(medicineIdStr.trim());
            quantity = Integer.parseInt(quantityStr.trim());
            price = Double.parseDouble(priceStr.trim());
        } catch (NumberFormatException e) {
            response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
            out.write("{\"success\": false, \"message\": \"Quantity and Price must be valid numeric values.\"}");
            return;
        }

        if (quantity <= 0) {
            response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
            out.write("{\"success\": false, \"message\": \"Quantity must be at least 1.\"}");
            return;
        }

        if (price < 0) {
            response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
            out.write("{\"success\": false, \"message\": \"Price cannot be negative.\"}");
            return;
        }

        Timestamp saleTimestamp;
        try {
            if (saleDateStr != null && !saleDateStr.trim().isEmpty()) {
                // If simple YYYY-MM-DD
                if (saleDateStr.trim().length() == 10) {
                    saleTimestamp = Timestamp.valueOf(saleDateStr.trim() + " 12:00:00");
                } else {
                    saleTimestamp = Timestamp.valueOf(saleDateStr.trim());
                }
            } else {
                saleTimestamp = new Timestamp(System.currentTimeMillis());
            }
        } catch (IllegalArgumentException e) {
            saleTimestamp = new Timestamp(System.currentTimeMillis());
        }

        double total = quantity * price;

        Connection con = null;
        try {
            con = DatabaseConnection.getConnection();
            con.setAutoCommit(false); // Begin Transaction

            // 1. Lock and verify medicine stock
            int currentStock = 0;
            String medicineName = "";
            String checkStockSql = "SELECT medicine_name, stock_quantity, selling_price FROM medicines WHERE medicine_id = ? FOR UPDATE";
            try (PreparedStatement ps = con.prepareStatement(checkStockSql)) {
                ps.setInt(1, medicineId);
                try (ResultSet rs = ps.executeQuery()) {
                    if (rs.next()) {
                        medicineName = rs.getString("medicine_name");
                        currentStock = rs.getInt("stock_quantity");
                    } else {
                        con.rollback();
                        response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                        out.write("{\"success\": false, \"message\": \"Medicine not found.\"}");
                        return;
                    }
                }
            }

            // Check if sufficient stock is available
            if (quantity > currentStock) {
                con.rollback();
                response.setStatus(HttpServletResponse.SC_CONFLICT);
                out.write("{\"success\": false, \"message\": \"Not enough stock available. Available stock: " + currentStock + "\"}");
                return;
            }

            // 2. Insert into sales
            int saleId;
            String insertSaleSql = "INSERT INTO sales (customer_name, sale_date, total_amount) VALUES (?, ?, ?)";
            try (PreparedStatement ps = con.prepareStatement(insertSaleSql, Statement.RETURN_GENERATED_KEYS)) {
                ps.setString(1, customer.trim());
                ps.setTimestamp(2, saleTimestamp);
                ps.setDouble(3, total);
                ps.executeUpdate();

                try (ResultSet keys = ps.getGeneratedKeys()) {
                    if (keys.next()) {
                        saleId = keys.getInt(1);
                    } else {
                        throw new SQLException("Failed to retrieve generated sale ID.");
                    }
                }
            }

            // 3. Insert into sale_items
            String insertItemSql = "INSERT INTO sale_items (sale_id, medicine_id, quantity, unit_price, subtotal) VALUES (?, ?, ?, ?, ?)";
            try (PreparedStatement ps = con.prepareStatement(insertItemSql)) {
                ps.setInt(1, saleId);
                ps.setInt(2, medicineId);
                ps.setInt(3, quantity);
                ps.setDouble(4, price);
                ps.setDouble(5, total);
                ps.executeUpdate();
            }

            // 4. Decrease stock safely
            String updateStockSql = "UPDATE medicines SET stock_quantity = stock_quantity - ? WHERE medicine_id = ? AND stock_quantity >= ?";
            try (PreparedStatement ps = con.prepareStatement(updateStockSql)) {
                ps.setInt(1, quantity);
                ps.setInt(2, medicineId);
                ps.setInt(3, quantity);
                int updatedRows = ps.executeUpdate();
                if (updatedRows == 0) {
                    con.rollback();
                    response.setStatus(HttpServletResponse.SC_CONFLICT);
                    out.write("{\"success\": false, \"message\": \"Stock update failed: Insufficient stock.\"}");
                    return;
                }
            }

            // 5. Automatically create a corresponding billing record
            String insertBillSql = "INSERT INTO billings (sale_id, bill_date, payment_method, amount, payment_status) VALUES (?, ?, ?, ?, 'PAID')";
            try (PreparedStatement ps = con.prepareStatement(insertBillSql)) {
                ps.setInt(1, saleId);
                ps.setTimestamp(2, saleTimestamp);
                ps.setString(3, paymentMethod);
                ps.setDouble(4, total);
                ps.executeUpdate();
            }

            con.commit(); // Transaction Successful

            out.write("{\"success\": true, \"message\": \"Sale recorded successfully.\", \"saleId\": " + saleId +
                    ", \"remainingStock\": " + (currentStock - quantity) + "}");

        } catch (SQLException e) {
            if (con != null) {
                try {
                    con.rollback();
                } catch (SQLException rb) {
                    getServletContext().log("Sale rollback failed: " + rb.getMessage(), rb);
                }
            }
            getServletContext().log("Sale recording error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"success\": false, \"message\": \"Transaction error: " + JsonUtil.escape(e.getMessage()) + "\"}");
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
