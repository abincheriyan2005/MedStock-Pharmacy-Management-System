package servlet;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;

@WebServlet("/expiry")
public class ExpiryServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("application/json;charset=UTF-8");
        response.setHeader("Cache-Control", "no-cache, no-store, must-revalidate");
        PrintWriter out = response.getWriter();

        String filter = request.getParameter("filter"); // all, expired, expiring, valid
        String daysParam = request.getParameter("days");
        int days = 30;
        if (daysParam != null && !daysParam.trim().isEmpty()) {
            try {
                days = Integer.parseInt(daysParam.trim());
            } catch (NumberFormatException ignored) {}
        }

        try (Connection con = DatabaseConnection.getConnection()) {

            String sql;
            if ("expired".equalsIgnoreCase(filter)) {
                sql = "SELECT medicine_id, medicine_name, category, batch_no, stock_quantity, expiry_date, " +
                        "DATEDIFF(expiry_date, CURDATE()) AS days_left " +
                        "FROM medicines WHERE expiry_date < CURDATE() ORDER BY expiry_date ASC";
            } else if ("expiring".equalsIgnoreCase(filter)) {
                sql = "SELECT medicine_id, medicine_name, category, batch_no, stock_quantity, expiry_date, " +
                        "DATEDIFF(expiry_date, CURDATE()) AS days_left " +
                        "FROM medicines WHERE expiry_date >= CURDATE() AND expiry_date <= DATE_ADD(CURDATE(), INTERVAL ? DAY) ORDER BY expiry_date ASC";
            } else {
                // all medicines with expiry status
                sql = "SELECT medicine_id, medicine_name, category, batch_no, stock_quantity, expiry_date, " +
                        "DATEDIFF(expiry_date, CURDATE()) AS days_left " +
                        "FROM medicines WHERE expiry_date IS NOT NULL ORDER BY expiry_date ASC";
            }

            try (PreparedStatement ps = con.prepareStatement(sql)) {
                if ("expiring".equalsIgnoreCase(filter)) {
                    ps.setInt(1, days);
                }

                try (ResultSet rs = ps.executeQuery()) {
                    StringBuilder sb = new StringBuilder("[");
                    boolean first = true;
                    while (rs.next()) {
                        if (!first) sb.append(",");
                        int daysLeft = rs.getInt("days_left");
                        String status;
                        String statusClass;

                        if (daysLeft < 0) {
                            status = "Expired";
                            statusClass = "expired";
                        } else if (daysLeft <= days) {
                            status = "Expiring Soon (" + daysLeft + "d)";
                            statusClass = "low";
                        } else {
                            status = "Valid";
                            statusClass = "available";
                        }

                        sb.append("{")
                                .append("\"id\":").append(rs.getInt("medicine_id")).append(",")
                                .append("\"name\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                                .append("\"category\":\"").append(JsonUtil.escape(rs.getString("category"))).append("\",")
                                .append("\"batchNo\":\"").append(JsonUtil.escape(rs.getString("batch_no"))).append("\",")
                                .append("\"stock\":").append(rs.getInt("stock_quantity")).append(",")
                                .append("\"expiry\":\"").append(rs.getString("expiry_date")).append("\",")
                                .append("\"daysLeft\":").append(daysLeft).append(",")
                                .append("\"status\":\"").append(status).append("\",")
                                .append("\"statusClass\":\"").append(statusClass).append("\"")
                                .append("}");
                        first = false;
                    }
                    sb.append("]");
                    out.write(sb.toString());
                }
            }

        } catch (SQLException e) {
            getServletContext().log("Expiry retrieval error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"error\": \"Database error loading expiry data: " + JsonUtil.escape(e.getMessage()) + "\"}");
        }
    }
}
