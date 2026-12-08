package servlet;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;

@WebServlet("/medicine")
public class MedicineServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("application/json;charset=UTF-8");
        response.setHeader("Cache-Control", "no-cache, no-store, must-revalidate");

        String search = request.getParameter("search");
        String idParam = request.getParameter("id");

        PrintWriter out = response.getWriter();

        try (Connection con = DatabaseConnection.getConnection()) {

            // Get single medicine by ID
            if (idParam != null && !idParam.trim().isEmpty()) {
                int id = Integer.parseInt(idParam.trim());
                String sql = "SELECT * FROM medicines WHERE medicine_id = ?";
                try (PreparedStatement ps = con.prepareStatement(sql)) {
                    ps.setInt(1, id);
                    try (ResultSet rs = ps.executeQuery()) {
                        if (rs.next()) {
                            out.write(formatMedicineJson(rs));
                        } else {
                            response.setStatus(HttpServletResponse.SC_NOT_FOUND);
                            out.write("{\"error\": \"Medicine not found\"}");
                        }
                    }
                }
                return;
            }

            // Get list with optional search query
            String sql;
            if (search != null && !search.trim().isEmpty()) {
                sql = "SELECT * FROM medicines WHERE medicine_name LIKE ? OR category LIKE ? OR batch_no LIKE ? ORDER BY medicine_id DESC";
            } else {
                sql = "SELECT * FROM medicines ORDER BY medicine_id DESC";
            }

            try (PreparedStatement ps = con.prepareStatement(sql)) {
                if (search != null && !search.trim().isEmpty()) {
                    String pattern = "%" + search.trim() + "%";
                    ps.setString(1, pattern);
                    ps.setString(2, pattern);
                    ps.setString(3, pattern);
                }

                try (ResultSet rs = ps.executeQuery()) {
                    StringBuilder sb = new StringBuilder("[");
                    boolean first = true;
                    while (rs.next()) {
                        if (!first) sb.append(",");
                        sb.append(formatMedicineJson(rs));
                        first = false;
                    }
                    sb.append("]");
                    out.write(sb.toString());
                }
            }

        } catch (Exception e) {
            getServletContext().log("Medicine retrieval error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"error\": \"Database error loading medicines: " + JsonUtil.escape(e.getMessage()) + "\"}");
        }
    }

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        request.setCharacterEncoding("UTF-8");
        response.setContentType("application/json;charset=UTF-8");
        PrintWriter out = response.getWriter();

        String action = request.getParameter("action");
        if (action == null) action = "add";

        try (Connection con = DatabaseConnection.getConnection()) {

            if ("delete".equalsIgnoreCase(action)) {
                String idParam = request.getParameter("id");
                if (idParam == null || idParam.trim().isEmpty()) {
                    response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                    out.write("{\"success\": false, \"message\": \"Medicine ID is required for deletion.\"}");
                    return;
                }
                int medicineId = Integer.parseInt(idParam.trim());

                // Check foreign keys in purchase_items or sale_items
                try (PreparedStatement checkSales = con.prepareStatement("SELECT COUNT(*) FROM sale_items WHERE medicine_id = ?");
                     PreparedStatement checkPurchases = con.prepareStatement("SELECT COUNT(*) FROM purchase_items WHERE medicine_id = ?")) {

                    checkSales.setInt(1, medicineId);
                    try (ResultSet rs = checkSales.executeQuery()) {
                        if (rs.next() && rs.getInt(1) > 0) {
                            response.setStatus(HttpServletResponse.SC_CONFLICT);
                            out.write("{\"success\": false, \"message\": \"Cannot delete: Medicine is linked to existing sales records.\"}");
                            return;
                        }
                    }

                    checkPurchases.setInt(1, medicineId);
                    try (ResultSet rs = checkPurchases.executeQuery()) {
                        if (rs.next() && rs.getInt(1) > 0) {
                            response.setStatus(HttpServletResponse.SC_CONFLICT);
                            out.write("{\"success\": false, \"message\": \"Cannot delete: Medicine is linked to existing purchase records.\"}");
                            return;
                        }
                    }
                }

                try (PreparedStatement ps = con.prepareStatement("DELETE FROM medicines WHERE medicine_id = ?")) {
                    ps.setInt(1, medicineId);
                    int affected = ps.executeUpdate();
                    if (affected > 0) {
                        out.write("{\"success\": true, \"message\": \"Medicine deleted successfully.\"}");
                    } else {
                        response.setStatus(HttpServletResponse.SC_NOT_FOUND);
                        out.write("{\"success\": false, \"message\": \"Medicine not found.\"}");
                    }
                }
                return;
            }

            // ADD or EDIT
            String name = request.getParameter("name");
            String category = request.getParameter("category");
            String batchNo = request.getParameter("batchNo");
            String manufacturer = request.getParameter("manufacturer");
            String purchasePriceStr = request.getParameter("purchasePrice");
            String sellingPriceStr = request.getParameter("sellingPrice");
            String quantityStr = request.getParameter("quantity");
            String expiryDate = request.getParameter("expiryDate");

            // Server-side validation
            if (name == null || name.trim().isEmpty()) {
                response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                out.write("{\"success\": false, \"message\": \"Medicine name is required.\"}");
                return;
            }

            double purchasePrice = 0.0;
            double sellingPrice = 0.0;
            int quantity = 0;

            try {
                if (purchasePriceStr != null && !purchasePriceStr.trim().isEmpty()) {
                    purchasePrice = Double.parseDouble(purchasePriceStr.trim());
                }
                if (sellingPriceStr != null && !sellingPriceStr.trim().isEmpty()) {
                    sellingPrice = Double.parseDouble(sellingPriceStr.trim());
                }
                if (quantityStr != null && !quantityStr.trim().isEmpty()) {
                    quantity = Integer.parseInt(quantityStr.trim());
                }
            } catch (NumberFormatException e) {
                response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                out.write("{\"success\": false, \"message\": \"Invalid price or quantity number format.\"}");
                return;
            }

            if (purchasePrice < 0 || sellingPrice < 0 || quantity < 0) {
                response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                out.write("{\"success\": false, \"message\": \"Prices and quantities cannot be negative.\"}");
                return;
            }

            Date sqlExpiryDate = null;
            if (expiryDate != null && !expiryDate.trim().isEmpty()) {
                try {
                    sqlExpiryDate = Date.valueOf(expiryDate.trim());
                } catch (IllegalArgumentException e) {
                    response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                    out.write("{\"success\": false, \"message\": \"Expiry date must be in YYYY-MM-DD format.\"}");
                    return;
                }
            }

            if ("edit".equalsIgnoreCase(action) || "update".equalsIgnoreCase(action)) {
                String idStr = request.getParameter("id");
                if (idStr == null || idStr.trim().isEmpty()) {
                    response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                    out.write("{\"success\": false, \"message\": \"Medicine ID is required for update.\"}");
                    return;
                }
                int id = Integer.parseInt(idStr.trim());

                String updateSql = "UPDATE medicines SET medicine_name = ?, category = ?, batch_no = ?, manufacturer = ?, " +
                        "purchase_price = ?, selling_price = ?, stock_quantity = ?, expiry_date = ? WHERE medicine_id = ?";
                try (PreparedStatement ps = con.prepareStatement(updateSql)) {
                    ps.setString(1, name.trim());
                    ps.setString(2, category != null ? category.trim() : "");
                    ps.setString(3, batchNo != null ? batchNo.trim() : "");
                    ps.setString(4, manufacturer != null ? manufacturer.trim() : "");
                    ps.setDouble(5, purchasePrice);
                    ps.setDouble(6, sellingPrice);
                    ps.setInt(7, quantity);
                    ps.setDate(8, sqlExpiryDate);
                    ps.setInt(9, id);

                    int affected = ps.executeUpdate();
                    if (affected > 0) {
                        out.write("{\"success\": true, \"message\": \"Medicine updated successfully.\"}");
                    } else {
                        response.setStatus(HttpServletResponse.SC_NOT_FOUND);
                        out.write("{\"success\": false, \"message\": \"Medicine ID not found.\"}");
                    }
                }
            } else {
                // ADD
                String insertSql = "INSERT INTO medicines (medicine_name, category, batch_no, manufacturer, purchase_price, selling_price, stock_quantity, expiry_date) " +
                        "VALUES (?, ?, ?, ?, ?, ?, ?, ?)";
                try (PreparedStatement ps = con.prepareStatement(insertSql, Statement.RETURN_GENERATED_KEYS)) {
                    ps.setString(1, name.trim());
                    ps.setString(2, category != null ? category.trim() : "");
                    ps.setString(3, batchNo != null ? batchNo.trim() : "");
                    ps.setString(4, manufacturer != null ? manufacturer.trim() : "");
                    ps.setDouble(5, purchasePrice);
                    ps.setDouble(6, sellingPrice);
                    ps.setInt(7, quantity);
                    ps.setDate(8, sqlExpiryDate);

                    ps.executeUpdate();
                    int generatedId = -1;
                    try (ResultSet keys = ps.getGeneratedKeys()) {
                        if (keys.next()) generatedId = keys.getInt(1);
                    }
                    out.write("{\"success\": true, \"message\": \"Medicine added successfully.\", \"id\": " + generatedId + "}");
                }
            }

        } catch (SQLException e) {
            getServletContext().log("Medicine save error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"success\": false, \"message\": \"Database error: " + JsonUtil.escape(e.getMessage()) + "\"}");
        }
    }

    private String formatMedicineJson(ResultSet rs) throws SQLException {
        int id = rs.getInt("medicine_id");
        String name = rs.getString("medicine_name");
        String category = rs.getString("category");
        String batchNo = rs.getString("batch_no");
        String manufacturer = rs.getString("manufacturer");
        double purchasePrice = rs.getDouble("purchase_price");
        double sellingPrice = rs.getDouble("selling_price");
        int stock = rs.getInt("stock_quantity");
        Date expiry = rs.getDate("expiry_date");

        String status = "Available";
        if (stock <= 10) status = "Low Stock";
        if (expiry != null && expiry.before(new java.util.Date())) status = "Expired";

        return "{" +
                "\"id\":" + id + "," +
                "\"name\":\"" + JsonUtil.escape(name) + "\"," +
                "\"category\":\"" + JsonUtil.escape(category != null ? category : "") + "\"," +
                "\"batchNo\":\"" + JsonUtil.escape(batchNo != null ? batchNo : "") + "\"," +
                "\"manufacturer\":\"" + JsonUtil.escape(manufacturer != null ? manufacturer : "") + "\"," +
                "\"purchasePrice\":" + purchasePrice + "," +
                "\"sellingPrice\":" + sellingPrice + "," +
                "\"price\":" + sellingPrice + "," +
                "\"quantity\":" + stock + "," +
                "\"stock\":" + stock + "," +
                "\"expiry\":\"" + (expiry != null ? expiry.toString() : "") + "\"," +
                "\"status\":\"" + status + "\"" +
                "}";
    }
}
