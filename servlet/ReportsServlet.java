package servlet;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;

@WebServlet("/reports")
public class ReportsServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("application/json;charset=UTF-8");
        response.setHeader("Cache-Control", "no-cache, no-store, must-revalidate");
        PrintWriter out = response.getWriter();

        String type = request.getParameter("type");
        String startDateStr = request.getParameter("startDate");
        String endDateStr = request.getParameter("endDate");

        if (type == null) type = "medicine";

        try (Connection con = DatabaseConnection.getConnection()) {

            switch (type.toLowerCase()) {

                case "sales": {
                    // Sales report by date range
                    StringBuilder sql = new StringBuilder("SELECT s.sale_id, s.sale_date, s.customer_name, s.total_amount, " +
                            "COALESCE((SELECT m.medicine_name FROM sale_items si JOIN medicines m ON si.medicine_id = m.medicine_id WHERE si.sale_id = s.sale_id LIMIT 1), 'N/A') AS medicine_name, " +
                            "COALESCE((SELECT SUM(si.quantity) FROM sale_items si WHERE si.sale_id = s.sale_id), 0) AS total_qty " +
                            "FROM sales s WHERE 1=1 ");

                    if (startDateStr != null && !startDateStr.trim().isEmpty()) {
                        sql.append(" AND DATE(s.sale_date) >= '").append(Date.valueOf(startDateStr.trim())).append("' ");
                    }
                    if (endDateStr != null && !endDateStr.trim().isEmpty()) {
                        sql.append(" AND DATE(s.sale_date) <= '").append(Date.valueOf(endDateStr.trim())).append("' ");
                    }
                    sql.append(" ORDER BY s.sale_id DESC");

                    int totalSalesCount = 0;
                    double totalRevenue = 0.0;
                    int totalUnitsSold = 0;
                    StringBuilder rowsJson = new StringBuilder("[");

                    try (PreparedStatement ps = con.prepareStatement(sql.toString());
                         ResultSet rs = ps.executeQuery()) {
                        boolean first = true;
                        while (rs.next()) {
                            totalSalesCount++;
                            double amount = rs.getDouble("total_amount");
                            int qty = rs.getInt("total_qty");
                            totalRevenue += amount;
                            totalUnitsSold += qty;

                            if (!first) rowsJson.append(",");
                            rowsJson.append("{")
                                    .append("\"id\":").append(rs.getInt("sale_id")).append(",")
                                    .append("\"date\":\"").append(rs.getString("sale_date")).append("\",")
                                    .append("\"customer\":\"").append(JsonUtil.escape(rs.getString("customer_name"))).append("\",")
                                    .append("\"medicine\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                                    .append("\"quantity\":").append(qty).append(",")
                                    .append("\"amount\":").append(amount)
                                    .append("}");
                            first = false;
                        }
                    }
                    rowsJson.append("]");

                    out.write("{" +
                            "\"type\":\"sales\"," +
                            "\"totalSales\":" + totalSalesCount + "," +
                            "\"totalRevenue\":" + totalRevenue + "," +
                            "\"totalUnitsSold\":" + totalUnitsSold + "," +
                            "\"records\":" + rowsJson.toString() +
                            "}");
                    break;
                }

                case "purchase": {
                    // Purchase report by date range
                    StringBuilder sql = new StringBuilder("SELECT p.purchase_id, p.purchase_date, p.total_amount, s.supplier_name, " +
                            "COALESCE((SELECT m.medicine_name FROM purchase_items pi JOIN medicines m ON pi.medicine_id = m.medicine_id WHERE pi.purchase_id = p.purchase_id LIMIT 1), 'N/A') AS medicine_name, " +
                            "COALESCE((SELECT SUM(pi.quantity) FROM purchase_items pi WHERE pi.purchase_id = p.purchase_id), 0) AS total_qty " +
                            "FROM purchases p JOIN suppliers s ON p.supplier_id = s.supplier_id WHERE 1=1 ");

                    if (startDateStr != null && !startDateStr.trim().isEmpty()) {
                        sql.append(" AND p.purchase_date >= '").append(Date.valueOf(startDateStr.trim())).append("' ");
                    }
                    if (endDateStr != null && !endDateStr.trim().isEmpty()) {
                        sql.append(" AND p.purchase_date <= '").append(Date.valueOf(endDateStr.trim())).append("' ");
                    }
                    sql.append(" ORDER BY p.purchase_id DESC");

                    int totalPurchasesCount = 0;
                    double totalExpense = 0.0;
                    int totalUnitsPurchased = 0;
                    StringBuilder rowsJson = new StringBuilder("[");

                    try (PreparedStatement ps = con.prepareStatement(sql.toString());
                         ResultSet rs = ps.executeQuery()) {
                        boolean first = true;
                        while (rs.next()) {
                            totalPurchasesCount++;
                            double amount = rs.getDouble("total_amount");
                            int qty = rs.getInt("total_qty");
                            totalExpense += amount;
                            totalUnitsPurchased += qty;

                            if (!first) rowsJson.append(",");
                            rowsJson.append("{")
                                    .append("\"id\":").append(rs.getInt("purchase_id")).append(",")
                                    .append("\"date\":\"").append(rs.getString("purchase_date")).append("\",")
                                    .append("\"supplier\":\"").append(JsonUtil.escape(rs.getString("supplier_name"))).append("\",")
                                    .append("\"medicine\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                                    .append("\"quantity\":").append(qty).append(",")
                                    .append("\"amount\":").append(amount)
                                    .append("}");
                            first = false;
                        }
                    }
                    rowsJson.append("]");

                    out.write("{" +
                            "\"type\":\"purchase\"," +
                            "\"totalPurchases\":" + totalPurchasesCount + "," +
                            "\"totalExpense\":" + totalExpense + "," +
                            "\"totalUnitsPurchased\":" + totalUnitsPurchased + "," +
                            "\"records\":" + rowsJson.toString() +
                            "}");
                    break;
                }

                case "stock": {
                    // Stock report
                    int totalMedicines = 0;
                    int totalStockQuantity = 0;
                    double totalInventoryValue = 0.0;
                    int lowStockCount = 0;

                    StringBuilder rowsJson = new StringBuilder("[");
                    String sql = "SELECT medicine_id, medicine_name, category, purchase_price, selling_price, stock_quantity, " +
                            "(purchase_price * stock_quantity) AS inventory_value " +
                            "FROM medicines ORDER BY stock_quantity ASC";

                    try (PreparedStatement ps = con.prepareStatement(sql);
                         ResultSet rs = ps.executeQuery()) {
                        boolean first = true;
                        while (rs.next()) {
                            totalMedicines++;
                            int qty = rs.getInt("stock_quantity");
                            double val = rs.getDouble("inventory_value");
                            totalStockQuantity += qty;
                            totalInventoryValue += val;
                            if (qty <= 10) lowStockCount++;

                            if (!first) rowsJson.append(",");
                            rowsJson.append("{")
                                    .append("\"id\":").append(rs.getInt("medicine_id")).append(",")
                                    .append("\"name\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                                    .append("\"category\":\"").append(JsonUtil.escape(rs.getString("category"))).append("\",")
                                    .append("\"price\":").append(rs.getDouble("selling_price")).append(",")
                                    .append("\"stock\":").append(qty).append(",")
                                    .append("\"value\":").append(val).append(",")
                                    .append("\"isLowStock\":").append(qty <= 10)
                                    .append("}");
                            first = false;
                        }
                    }
                    rowsJson.append("]");

                    out.write("{" +
                            "\"type\":\"stock\"," +
                            "\"totalMedicines\":" + totalMedicines + "," +
                            "\"totalStockQuantity\":" + totalStockQuantity + "," +
                            "\"totalInventoryValue\":" + totalInventoryValue + "," +
                            "\"lowStockCount\":" + lowStockCount + "," +
                            "\"records\":" + rowsJson.toString() +
                            "}");
                    break;
                }

                case "expiry": {
                    // Expiry report
                    int expiredCount = 0;
                    int expiringSoonCount = 0;
                    int validCount = 0;

                    StringBuilder rowsJson = new StringBuilder("[");
                    String sql = "SELECT medicine_id, medicine_name, batch_no, stock_quantity, expiry_date, " +
                            "DATEDIFF(expiry_date, CURDATE()) AS days_left " +
                            "FROM medicines WHERE expiry_date IS NOT NULL ORDER BY expiry_date ASC";

                    try (PreparedStatement ps = con.prepareStatement(sql);
                         ResultSet rs = ps.executeQuery()) {
                        boolean first = true;
                        while (rs.next()) {
                            int daysLeft = rs.getInt("days_left");
                            String status;
                            if (daysLeft < 0) {
                                expiredCount++;
                                status = "Expired";
                            } else if (daysLeft <= 30) {
                                expiringSoonCount++;
                                status = "Expiring Soon";
                            } else {
                                validCount++;
                                status = "Valid";
                            }

                            if (!first) rowsJson.append(",");
                            rowsJson.append("{")
                                    .append("\"id\":").append(rs.getInt("medicine_id")).append(",")
                                    .append("\"name\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                                    .append("\"batchNo\":\"").append(JsonUtil.escape(rs.getString("batch_no"))).append("\",")
                                    .append("\"stock\":").append(rs.getInt("stock_quantity")).append(",")
                                    .append("\"expiry\":\"").append(rs.getString("expiry_date")).append("\",")
                                    .append("\"daysLeft\":").append(daysLeft).append(",")
                                    .append("\"status\":\"").append(status).append("\"")
                                    .append("}");
                            first = false;
                        }
                    }
                    rowsJson.append("]");

                    out.write("{" +
                            "\"type\":\"expiry\"," +
                            "\"expiredCount\":" + expiredCount + "," +
                            "\"expiringSoonCount\":" + expiringSoonCount + "," +
                            "\"validCount\":" + validCount + "," +
                            "\"records\":" + rowsJson.toString() +
                            "}");
                    break;
                }

                case "supplier": {
                    // Supplier report
                    int totalSuppliers = 0;
                    StringBuilder rowsJson = new StringBuilder("[");
                    String sql = "SELECT s.supplier_id, s.supplier_name, s.phone, s.email, " +
                            "COALESCE(COUNT(p.purchase_id), 0) AS total_orders, " +
                            "COALESCE(SUM(p.total_amount), 0.0) AS total_spent " +
                            "FROM suppliers s " +
                            "LEFT JOIN purchases p ON s.supplier_id = p.supplier_id " +
                            "GROUP BY s.supplier_id, s.supplier_name, s.phone, s.email " +
                            "ORDER BY total_spent DESC";

                    try (PreparedStatement ps = con.prepareStatement(sql);
                         ResultSet rs = ps.executeQuery()) {
                        boolean first = true;
                        while (rs.next()) {
                            totalSuppliers++;
                            if (!first) rowsJson.append(",");
                            rowsJson.append("{")
                                    .append("\"id\":").append(rs.getInt("supplier_id")).append(",")
                                    .append("\"name\":\"").append(JsonUtil.escape(rs.getString("supplier_name"))).append("\",")
                                    .append("\"phone\":\"").append(JsonUtil.escape(rs.getString("phone"))).append("\",")
                                    .append("\"email\":\"").append(JsonUtil.escape(rs.getString("email"))).append("\",")
                                    .append("\"orders\":").append(rs.getInt("total_orders")).append(",")
                                    .append("\"totalSpent\":").append(rs.getDouble("total_spent"))
                                    .append("}");
                            first = false;
                        }
                    }
                    rowsJson.append("]");

                    out.write("{" +
                            "\"type\":\"supplier\"," +
                            "\"totalSuppliers\":" + totalSuppliers + "," +
                            "\"records\":" + rowsJson.toString() +
                            "}");
                    break;
                }

                case "medicine":
                default: {
                    // Medicine report
                    int totalMedicines = 0;
                    StringBuilder rowsJson = new StringBuilder("[");
                    String sql = "SELECT medicine_id, medicine_name, category, batch_no, manufacturer, purchase_price, selling_price, stock_quantity, expiry_date FROM medicines ORDER BY medicine_id ASC";

                    try (PreparedStatement ps = con.prepareStatement(sql);
                         ResultSet rs = ps.executeQuery()) {
                        boolean first = true;
                        while (rs.next()) {
                            totalMedicines++;
                            if (!first) rowsJson.append(",");
                            rowsJson.append("{")
                                    .append("\"id\":").append(rs.getInt("medicine_id")).append(",")
                                    .append("\"name\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                                    .append("\"category\":\"").append(JsonUtil.escape(rs.getString("category"))).append("\",")
                                    .append("\"batchNo\":\"").append(JsonUtil.escape(rs.getString("batch_no"))).append("\",")
                                    .append("\"manufacturer\":\"").append(JsonUtil.escape(rs.getString("manufacturer"))).append("\",")
                                    .append("\"purchasePrice\":").append(rs.getDouble("purchase_price")).append(",")
                                    .append("\"sellingPrice\":").append(rs.getDouble("selling_price")).append(",")
                                    .append("\"stock\":").append(rs.getInt("stock_quantity")).append(",")
                                    .append("\"expiry\":\"").append(rs.getString("expiry_date") != null ? rs.getString("expiry_date") : "").append("\"")
                                    .append("}");
                            first = false;
                        }
                    }
                    rowsJson.append("]");

                    out.write("{" +
                            "\"type\":\"medicine\"," +
                            "\"totalMedicines\":" + totalMedicines + "," +
                            "\"records\":" + rowsJson.toString() +
                            "}");
                    break;
                }
            }

        } catch (SQLException e) {
            getServletContext().log("Report retrieval error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"error\": \"Database error loading report: " + JsonUtil.escape(e.getMessage()) + "\"}");
        }
    }
}
