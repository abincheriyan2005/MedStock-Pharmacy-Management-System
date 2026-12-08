package servlet;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.io.PrintWriter;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

@WebServlet("/dashboard-data")
public class DashboardServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("application/json;charset=UTF-8");
        response.setHeader("Cache-Control", "no-cache, no-store, must-revalidate");

        PrintWriter out = response.getWriter();

        int medicineCount = 0;
        int totalStock = 0;
        int supplierCount = 0;
        int lowStockCount = 0;
        int purchaseCount = 0;
        int salesCount = 0;
        double totalSalesRevenue = 0.0;

        StringBuilder recentSalesJson = new StringBuilder("[");
        StringBuilder lowStockJson = new StringBuilder("[");
        StringBuilder expiryAlertsJson = new StringBuilder("[");

        try (Connection con = DatabaseConnection.getConnection()) {

            // 1. Medicine and Stock statistics
            try (PreparedStatement ps = con.prepareStatement(
                    "SELECT COUNT(*) AS total_meds, COALESCE(SUM(stock_quantity), 0) AS total_qty FROM medicines");
                 ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    medicineCount = rs.getInt("total_meds");
                    totalStock = rs.getInt("total_qty");
                }
            }

            // 2. Supplier count
            try (PreparedStatement ps = con.prepareStatement("SELECT COUNT(*) AS total_suppliers FROM suppliers");
                 ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    supplierCount = rs.getInt("total_suppliers");
                }
            }

            // 3. Low stock count (<= 10)
            try (PreparedStatement ps = con.prepareStatement("SELECT COUNT(*) AS low_count FROM medicines WHERE stock_quantity <= 10");
                 ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    lowStockCount = rs.getInt("low_count");
                }
            }

            // 4. Purchases count
            try (PreparedStatement ps = con.prepareStatement("SELECT COUNT(*) AS total_purchases FROM purchases");
                 ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    purchaseCount = rs.getInt("total_purchases");
                }
            }

            // 5. Sales statistics
            try (PreparedStatement ps = con.prepareStatement("SELECT COUNT(*) AS total_sales, COALESCE(SUM(total_amount), 0) AS total_revenue FROM sales");
                 ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    salesCount = rs.getInt("total_sales");
                    totalSalesRevenue = rs.getDouble("total_revenue");
                }
            }

            // 6. Recent 5 sales with primary medicine name
            String recentSalesSql =
                    "SELECT s.sale_id, s.customer_name, s.sale_date, s.total_amount, " +
                    "       COALESCE((SELECT m.medicine_name FROM sale_items si JOIN medicines m ON si.medicine_id = m.medicine_id WHERE si.sale_id = s.sale_id LIMIT 1), 'Multiple Medicines') AS medicine_name, " +
                    "       COALESCE((SELECT SUM(si.quantity) FROM sale_items si WHERE si.sale_id = s.sale_id), 0) AS total_qty " +
                    "FROM sales s " +
                    "ORDER BY s.sale_id DESC LIMIT 5";

            try (PreparedStatement ps = con.prepareStatement(recentSalesSql);
                 ResultSet rs = ps.executeQuery()) {
                boolean first = true;
                while (rs.next()) {
                    if (!first) recentSalesJson.append(",");
                    recentSalesJson.append("{")
                            .append("\"id\":").append(rs.getInt("sale_id")).append(",")
                            .append("\"customer\":\"").append(JsonUtil.escape(rs.getString("customer_name"))).append("\",")
                            .append("\"medicine\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                            .append("\"quantity\":").append(rs.getInt("total_qty")).append(",")
                            .append("\"total\":").append(rs.getDouble("total_amount")).append(",")
                            .append("\"date\":\"").append(rs.getString("sale_date") != null ? rs.getString("sale_date") : "").append("\"")
                            .append("}");
                    first = false;
                }
            }

            // 7. Low stock medicines list
            try (PreparedStatement ps = con.prepareStatement(
                    "SELECT medicine_id, medicine_name, stock_quantity, category FROM medicines WHERE stock_quantity <= 10 ORDER BY stock_quantity ASC LIMIT 10");
                 ResultSet rs = ps.executeQuery()) {
                boolean first = true;
                while (rs.next()) {
                    if (!first) lowStockJson.append(",");
                    lowStockJson.append("{")
                            .append("\"id\":").append(rs.getInt("medicine_id")).append(",")
                            .append("\"name\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                            .append("\"category\":\"").append(JsonUtil.escape(rs.getString("category"))).append("\",")
                            .append("\"quantity\":").append(rs.getInt("stock_quantity"))
                            .append("}");
                    first = false;
                }
            }

            // 8. Expiry alerts (within 30 days or already expired)
            try (PreparedStatement ps = con.prepareStatement(
                    "SELECT medicine_id, medicine_name, expiry_date, DATEDIFF(expiry_date, CURDATE()) AS days_left " +
                    "FROM medicines " +
                    "WHERE expiry_date IS NOT NULL AND expiry_date <= DATE_ADD(CURDATE(), INTERVAL 30 DAY) " +
                    "ORDER BY expiry_date ASC LIMIT 10");
                 ResultSet rs = ps.executeQuery()) {
                boolean first = true;
                while (rs.next()) {
                    if (!first) expiryAlertsJson.append(",");
                    int daysLeft = rs.getInt("days_left");
                    String status = daysLeft < 0 ? "Expired" : (daysLeft == 0 ? "Expires Today" : "Expiring in " + daysLeft + " days");
                    expiryAlertsJson.append("{")
                            .append("\"id\":").append(rs.getInt("medicine_id")).append(",")
                            .append("\"name\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                            .append("\"expiry\":\"").append(rs.getString("expiry_date")).append("\",")
                            .append("\"status\":\"").append(JsonUtil.escape(status)).append("\",")
                            .append("\"isExpired\":").append(daysLeft < 0)
                            .append("}");
                    first = false;
                }
            }

        } catch (SQLException e) {
            getServletContext().log("Dashboard data load error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"error\": \"Failed to retrieve dashboard statistics.\"}");
            return;
        }

        recentSalesJson.append("]");
        lowStockJson.append("]");
        expiryAlertsJson.append("]");

        out.write("{" +
                "\"medicineCount\":" + medicineCount + "," +
                "\"stockCount\":" + totalStock + "," +
                "\"supplierCount\":" + supplierCount + "," +
                "\"lowStockCount\":" + lowStockCount + "," +
                "\"purchaseCount\":" + purchaseCount + "," +
                "\"salesCount\":" + salesCount + "," +
                "\"totalSalesRevenue\":" + totalSalesRevenue + "," +
                "\"recentSales\":" + recentSalesJson.toString() + "," +
                "\"lowStockList\":" + lowStockJson.toString() + "," +
                "\"expiryList\":" + expiryAlertsJson.toString() +
                "}");
    }
}
