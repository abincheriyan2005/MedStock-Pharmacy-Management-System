package servlet;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.io.PrintWriter;
import java.sql.*;

@WebServlet("/supplier")
public class SupplierServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        response.setContentType("application/json;charset=UTF-8");
        response.setHeader("Cache-Control", "no-cache, no-store, must-revalidate");

        String search = request.getParameter("search");
        String idParam = request.getParameter("id");
        PrintWriter out = response.getWriter();

        try (Connection con = DatabaseConnection.getConnection()) {

            if (idParam != null && !idParam.trim().isEmpty()) {
                int id = Integer.parseInt(idParam.trim());
                try (PreparedStatement ps = con.prepareStatement("SELECT * FROM suppliers WHERE supplier_id = ?")) {
                    ps.setInt(1, id);
                    try (ResultSet rs = ps.executeQuery()) {
                        if (rs.next()) {
                            out.write(formatSupplierJson(rs));
                        } else {
                            response.setStatus(HttpServletResponse.SC_NOT_FOUND);
                            out.write("{\"error\": \"Supplier not found\"}");
                        }
                    }
                }
                return;
            }

            String sql;
            if (search != null && !search.trim().isEmpty()) {
                sql = "SELECT * FROM suppliers WHERE supplier_name LIKE ? OR phone LIKE ? OR email LIKE ? ORDER BY supplier_id DESC";
            } else {
                sql = "SELECT * FROM suppliers ORDER BY supplier_id DESC";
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
                        sb.append(formatSupplierJson(rs));
                        first = false;
                    }
                    sb.append("]");
                    out.write(sb.toString());
                }
            }

        } catch (SQLException e) {
            getServletContext().log("Supplier retrieval error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"error\": \"Database error loading suppliers: " + JsonUtil.escape(e.getMessage()) + "\"}");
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
                    out.write("{\"success\": false, \"message\": \"Supplier ID is required for deletion.\"}");
                    return;
                }
                int supplierId = Integer.parseInt(idParam.trim());

                // Preserve historical purchase records: prevent delete if linked to purchases
                try (PreparedStatement check = con.prepareStatement("SELECT COUNT(*) FROM purchases WHERE supplier_id = ?")) {
                    check.setInt(1, supplierId);
                    try (ResultSet rs = check.executeQuery()) {
                        if (rs.next() && rs.getInt(1) > 0) {
                            response.setStatus(HttpServletResponse.SC_CONFLICT);
                            out.write("{\"success\": false, \"message\": \"Cannot delete supplier: Historical purchase records exist for this supplier.\"}");
                            return;
                        }
                    }
                }

                try (PreparedStatement ps = con.prepareStatement("DELETE FROM suppliers WHERE supplier_id = ?")) {
                    ps.setInt(1, supplierId);
                    int affected = ps.executeUpdate();
                    if (affected > 0) {
                        out.write("{\"success\": true, \"message\": \"Supplier deleted successfully.\"}");
                    } else {
                        response.setStatus(HttpServletResponse.SC_NOT_FOUND);
                        out.write("{\"success\": false, \"message\": \"Supplier ID not found.\"}");
                    }
                }
                return;
            }

            // ADD or EDIT
            String name = request.getParameter("name");
            String phone = request.getParameter("phone");
            String email = request.getParameter("email");
            String address = request.getParameter("address");

            if (name == null || name.trim().isEmpty()) {
                response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                out.write("{\"success\": false, \"message\": \"Supplier name is required.\"}");
                return;
            }

            if ("edit".equalsIgnoreCase(action) || "update".equalsIgnoreCase(action)) {
                String idParam = request.getParameter("id");
                if (idParam == null || idParam.trim().isEmpty()) {
                    response.setStatus(HttpServletResponse.SC_BAD_REQUEST);
                    out.write("{\"success\": false, \"message\": \"Supplier ID is required for update.\"}");
                    return;
                }
                int id = Integer.parseInt(idParam.trim());

                try (PreparedStatement ps = con.prepareStatement(
                        "UPDATE suppliers SET supplier_name = ?, phone = ?, email = ?, address = ? WHERE supplier_id = ?")) {
                    ps.setString(1, name.trim());
                    ps.setString(2, phone != null ? phone.trim() : "");
                    ps.setString(3, email != null ? email.trim() : "");
                    ps.setString(4, address != null ? address.trim() : "");
                    ps.setInt(5, id);

                    int affected = ps.executeUpdate();
                    if (affected > 0) {
                        out.write("{\"success\": true, \"message\": \"Supplier updated successfully.\"}");
                    } else {
                        response.setStatus(HttpServletResponse.SC_NOT_FOUND);
                        out.write("{\"success\": false, \"message\": \"Supplier not found.\"}");
                    }
                }
            } else {
                // ADD
                try (PreparedStatement ps = con.prepareStatement(
                        "INSERT INTO suppliers (supplier_name, phone, email, address) VALUES (?, ?, ?, ?)",
                        Statement.RETURN_GENERATED_KEYS)) {
                    ps.setString(1, name.trim());
                    ps.setString(2, phone != null ? phone.trim() : "");
                    ps.setString(3, email != null ? email.trim() : "");
                    ps.setString(4, address != null ? address.trim() : "");
                    ps.executeUpdate();

                    int newId = -1;
                    try (ResultSet keys = ps.getGeneratedKeys()) {
                        if (keys.next()) newId = keys.getInt(1);
                    }
                    out.write("{\"success\": true, \"message\": \"Supplier added successfully.\", \"id\": " + newId + "}");
                }
            }

        } catch (SQLException e) {
            getServletContext().log("Supplier save error: " + e.getMessage(), e);
            response.setStatus(HttpServletResponse.SC_INTERNAL_SERVER_ERROR);
            out.write("{\"success\": false, \"message\": \"Database error: " + JsonUtil.escape(e.getMessage()) + "\"}");
        }
    }

    private String formatSupplierJson(ResultSet rs) throws SQLException {
        int id = rs.getInt("supplier_id");
        String name = rs.getString("supplier_name");
        String phone = rs.getString("phone");
        String email = rs.getString("email");
        String address = rs.getString("address");

        return "{" +
                "\"id\":" + id + "," +
                "\"name\":\"" + JsonUtil.escape(name) + "\"," +
                "\"phone\":\"" + JsonUtil.escape(phone != null ? phone : "") + "\"," +
                "\"email\":\"" + JsonUtil.escape(email != null ? email : "") + "\"," +
                "\"address\":\"" + JsonUtil.escape(address != null ? address : "") + "\"" +
                "}";
    }
}
