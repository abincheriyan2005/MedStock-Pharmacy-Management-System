package servlet;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;

@WebServlet("/billing")
public class BillingServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("application/json;charset=UTF-8");
        response.setHeader("Cache-Control", "no-cache, no-store, must-revalidate");
        PrintWriter out = response.getWriter();

        String idParam = request.getParameter("id");
        String saleIdParam = request.getParameter("saleId");

        try (Connection con = DatabaseConnection.getConnection()) {

            // Get specific bill with line items
            if ((idParam != null && !idParam.trim().isEmpty()) || (saleIdParam != null && !saleIdParam.trim().isEmpty())) {
                String billSql;
                int paramVal;
                if (idParam != null && !idParam.trim().isEmpty()) {
                    billSql = "SELECT b.*, s.customer_name, s.sale_date FROM billings b JOIN sales s ON b.sale_id = s.sale_id WHERE b.billing_id = ?";
                    paramVal = Integer.parseInt(idParam.trim());
                } else {
                    billSql = "SELECT b.*, s.customer_name, s.sale_date FROM billings b JOIN sales s ON b.sale_id = s.sale_id WHERE b.sale_id = ?";
                    paramVal = Integer.parseInt(saleIdParam.trim());
                }

                try (PreparedStatement ps = con.prepareStatement(billSql)) {
                    ps.setInt(1, paramVal);
                    try (ResultSet rs = ps.executeQuery()) {
                        if (rs.next()) {
                            int billingId = rs.getInt("billing_id");
                            int saleId = rs.getInt("sale_id");
                            String customer = rs.getString("customer_name");
                            String billDate = rs.getString("bill_date");
                            String paymentMethod = rs.getString("payment_method");
                            double amount = rs.getDouble("amount");
                            String paymentStatus = rs.getString("payment_status");

                            // Fetch sale line items
                            StringBuilder itemsJson = new StringBuilder("[");
                            String itemsSql = "SELECT si.*, m.medicine_name FROM sale_items si JOIN medicines m ON si.medicine_id = m.medicine_id WHERE si.sale_id = ?";
                            try (PreparedStatement itemPs = con.prepareStatement(itemsSql)) {
                                itemPs.setInt(1, saleId);
                                try (ResultSet itemRs = itemPs.executeQuery()) {
                                    boolean first = true;
                                    while (itemRs.next()) {
                                        if (!first) itemsJson.append(",");
                                        itemsJson.append("{")
                                                .append("\"medicineId\":").append(itemRs.getInt("medicine_id")).append(",")
                                                .append("\"medicineName\":\"").append(JsonUtil.escape(itemRs.getString("medicine_name"))).append("\",")
                                                .append("\"quantity\":").append(itemRs.getInt("quantity")).append(",")
                                                .append("\"unitPrice\":").append(itemRs.getDouble("unit_price")).append(",")
                                                .append("\"subtotal\":").append(itemRs.getDouble("subtotal"))
                                                .append("}");
                                        first = false;
                                    }
                                }
                            }
                            itemsJson.append("]");

                            out.write("{" +
                                    "\"billingId\":" + billingId + "," +
                                    "\"saleId\":" + saleId + "," +
                                    "\"customer\":\"" + JsonUtil.escape(customer) + "\"," +
                                    "\"date\":\"" + (billDate != null ? billDate : "") + "\"," +
                                    "\"paymentMethod\":\"" + JsonUtil.escape(paymentMethod) + "\"," +
                                    "\"amount\":" + amount + "," +
                                    "\"status\":\"" + JsonUtil.escape(paymentStatus) + "\"," +
                                    "\"items\":" + itemsJson.toString() +
                                    "}");
                            return;
                        } else {
                            response.setStatus(HttpServletResponse.SC_NOT_FOUND);
                            out.write("{\"error\": \"Bill not found.\"}");
                            return;
                        }
                    }
                }
            }

            // List all bills
            String listSql = "SELECT b.billing_id, b.sale_id, b.bill_date, b.payment_method, b.amount, b.payment_status, " +
                    "s.customer_name, " +
                    "COALESCE((SELECT m.medicine_name FROM sale_items si JOIN medicines m ON si.medicine_id = m.medicine_id WHERE si.sale_id = b.sale_id LIMIT 1), 'Multiple Medicines') AS medicine_name, " +
                    "COALESCE((SELECT SUM(si.quantity) FROM sale_items si WHERE si.sale_id = b.sale_id), 1) AS total_qty " +
                    "FROM billings b " +
                    "JOIN sales s ON b.sale_id = s.sale_id " +
                    "ORDER BY b.billing_id DESC";

            try (PreparedStatement ps = con.prepareStatement(listSql);
                 ResultSet rs = ps.executeQuery()) {
                StringBuilder sb = new StringBuilder("[");
                boolean first = true;
                while (rs.next()) {
                    if (!first) sb.append(",");
                    sb.append("{")
                            .append("\"billingId\":").append(rs.getInt("billing_id")).append(",")
                            .append("\"saleId\":").append(rs.getInt("sale_id")).append(",")
                            .append("\"customer\":\"").append(JsonUtil.escape(rs.getString("customer_name"))).append("\",")
                            .append("\"medicine\":\"").append(JsonUtil.escape(rs.getString("medicine_name"))).append("\",")
                            .append("\"quantity\":").append(rs.getInt("total_qty")).append(",")
                            .append("\"total\":").append(rs.getDouble("amount")).append(",")
                            .append("\"amount\":").append(rs.getDouble("amount")).append(",")
                            .append("\"date\":\"").append(rs.getString("bill_date") != null ? rs.getString("bill_date") : "").append("\",")
                            .append("\"paymentMethod\":\"").append(JsonUtil.escape(rs.getString("payment_method"))).append("\",")
                            .append("\"status\":\"").append(JsonUtil.escape(rs.getString("payment_status"))).append("\"")
                            .append("}");
                    first = false;
                }
                sb.append("]");
                out.write(sb.toString());
            }

        } catch (SQLException e) {
            getServletContext().log("Billing retrieval error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"error\": \"Database error loading bills: " + JsonUtil.escape(e.getMessage()) + "\"}");
        }
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        request.setCharacterEncoding("UTF-8");
        response.setContentType("application/json;charset=UTF-8");
        PrintWriter out = response.getWriter();

        String saleIdStr = request.getParameter("saleId");
        String paymentMethod = request.getParameter("paymentMethod");
        if (paymentMethod == null || paymentMethod.trim().isEmpty()) {
            paymentMethod = "Cash";
        }

        if (saleIdStr == null || saleIdStr.trim().isEmpty()) {
            response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
            out.write("{\"success\": false, \"message\": \"Sale ID is required.\"}");
            return;
        }

        int saleId = Integer.parseInt(saleIdStr.trim());

        try (Connection con = DatabaseConnection.getConnection()) {

            // Prevent duplicate bills for the same sale
            try (PreparedStatement check = con.prepareStatement("SELECT billing_id FROM billings WHERE sale_id = ?")) {
                check.setInt(1, saleId);
                try (ResultSet rs = check.executeQuery()) {
                    if (rs.next()) {
                        out.write("{\"success\": true, \"message\": \"Bill already exists for this sale.\", \"billingId\": " + rs.getInt("billing_id") + "}");
                        return;
                    }
                }
            }

            // Get total amount from sale
            double saleAmount = 0.0;
            try (PreparedStatement getSale = con.prepareStatement("SELECT total_amount FROM sales WHERE sale_id = ?")) {
                getSale.setInt(1, saleId);
                try (ResultSet rs = getSale.executeQuery()) {
                    if (rs.next()) {
                        saleAmount = rs.getDouble("total_amount");
                    } else {
                        response.setStatus(HttpServletResponse.SC_NOT_FOUND);
                        out.write("{\"success\": false, \"message\": \"Sale record not found.\"}");
                        return;
                    }
                }
            }

            // Insert new bill
            String insertSql = "INSERT INTO billings (sale_id, bill_date, payment_method, amount, payment_status) VALUES (?, NOW(), ?, ?, 'PAID')";
            try (PreparedStatement ps = con.prepareStatement(insertSql, Statement.RETURN_GENERATED_KEYS)) {
                ps.setInt(1, saleId);
                ps.setString(2, paymentMethod.trim());
                ps.setDouble(3, saleAmount);
                ps.executeUpdate();

                int newBillId = -1;
                try (ResultSet keys = ps.getGeneratedKeys()) {
                    if (keys.next()) newBillId = keys.getInt(1);
                }
                out.write("{\"success\": true, \"message\": \"Bill created successfully.\", \"billingId\": " + newBillId + "}");
            }

        } catch (SQLException e) {
            getServletContext().log("Billing creation error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"success\": false, \"message\": \"Database error: " + JsonUtil.escape(e.getMessage()) + "\"}");
        }
    }
}
