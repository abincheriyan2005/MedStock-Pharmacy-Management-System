package servlet;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

@WebServlet("/login")
public class LoginServlet extends HttpServlet {

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {

        request.setCharacterEncoding("UTF-8");

        String username = request.getParameter("username");
        String password = request.getParameter("password");

        String loginPage = request.getContextPath() + "/login.html";

        if (username == null || username.trim().isEmpty()) {
            response.sendRedirect(loginPage + "?error=UsernameRequired");
            return;
        }

        if (password == null || password.isEmpty()) {
            response.sendRedirect(loginPage + "?error=PasswordRequired");
            return;
        }

        String sql = "SELECT user_id, username, password, role FROM users WHERE username = ?";

        try (Connection con = DatabaseConnection.getConnection();
             PreparedStatement ps = con.prepareStatement(sql)) {

            ps.setString(1, username.trim());

            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) {
                    int userId = rs.getInt("user_id");
                    String dbUsername = rs.getString("username");
                    String dbPassword = rs.getString("password");
                    String role = rs.getString("role");

                    // Verify salted PBKDF2 hash or legacy plain-text
                    if (PasswordUtil.verifyPassword(password, dbPassword)) {

                        // Transparently migrate plain-text password to salted PBKDF2 hash
                        if (PasswordUtil.isLegacyPlainText(dbPassword)) {
                            try (PreparedStatement updatePs = con.prepareStatement(
                                    "UPDATE users SET password = ? WHERE user_id = ?")) {
                                String newHashedPassword = PasswordUtil.hashPassword(password);
                                updatePs.setString(1, newHashedPassword);
                                updatePs.setInt(2, userId);
                                updatePs.executeUpdate();
                                getServletContext().log("Upgraded legacy password to salted PBKDF2 for user: " + dbUsername);
                            } catch (SQLException ex) {
                                getServletContext().log("Could not auto-upgrade password hash: " + ex.getMessage());
                            }
                        }

                        // Prevent session fixation by invalidating old session
                        HttpSession oldSession = request.getSession(false);
                        if (oldSession != null) {
                            oldSession.invalidate();
                        }

                        // Create clean new session
                        HttpSession session = request.getSession(true);
                        session.setAttribute("userId", userId);
                        session.setAttribute("username", dbUsername);
                        session.setAttribute("role", (role != null ? role.toUpperCase() : "ADMIN"));

                        // Redirect to protected dashboard
                        response.sendRedirect(request.getContextPath() + "/dashboard.jsp");
                        return;
                    }
                }

                // If user not found or password verification failed
                response.sendRedirect(loginPage + "?error=InvalidCredentials");
            }

        } catch (SQLException e) {
            getServletContext().log("MedStock database login failed: " + e.getMessage(), e);
            response.sendRedirect(loginPage + "?error=DatabaseError");
        }
    }

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        response.sendRedirect(request.getContextPath() + "/login.html");
    }
}
