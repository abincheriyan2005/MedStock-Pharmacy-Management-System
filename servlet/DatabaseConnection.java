package servlet;

import java.io.InputStream;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;
import java.util.Properties;

/**
 * Manages database connectivity for the MedStock application.
 * Supports configurable credentials via db.properties, environment variables,
 * or sensible local development defaults.
 */
public class DatabaseConnection {

    private static String url = "jdbc:mysql://localhost:3306/medstock?useSSL=false&allowPublicKeyRetrieval=true&serverTimezone=UTC&characterEncoding=UTF-8";
    private static String user = "root";
    private static String password = "root123";

    static {
        try {
            // Explicitly load MySQL Connector/J driver for Tomcat classloader
            Class.forName("com.mysql.cj.jdbc.Driver");
        } catch (ClassNotFoundException e) {
            System.err.println("[MedStock DB] MySQL JDBC Driver class not found: " + e.getMessage());
        }

        // Load configuration from db.properties if available
        try (InputStream in = DatabaseConnection.class.getClassLoader().getResourceAsStream("db.properties")) {
            if (in != null) {
                Properties props = new Properties();
                props.load(in);
                if (props.getProperty("db.url") != null && !props.getProperty("db.url").trim().isEmpty()) {
                    url = props.getProperty("db.url").trim();
                }
                if (props.getProperty("db.user") != null && !props.getProperty("db.user").trim().isEmpty()) {
                    user = props.getProperty("db.user").trim();
                }
                if (props.getProperty("db.password") != null) {
                    password = props.getProperty("db.password").trim();
                }
                System.out.println("[MedStock DB] Loaded database configuration from db.properties");
            }
        } catch (Exception e) {
            System.err.println("[MedStock DB] Could not read db.properties, using defaults: " + e.getMessage());
        }

        // Environment variables override properties file if set
        String envUrl = System.getenv("MEDSTOCK_DB_URL");
        if (envUrl != null && !envUrl.trim().isEmpty()) {
            url = envUrl.trim();
        }
        String envUser = System.getenv("MEDSTOCK_DB_USER");
        if (envUser != null && !envUser.trim().isEmpty()) {
            user = envUser.trim();
        }
        String envPass = System.getenv("MEDSTOCK_DB_PASSWORD");
        if (envPass != null) {
            password = envPass.trim();
        }
    }

    public static Connection getConnection() throws SQLException {
        try {
            return DriverManager.getConnection(url, user, password);
        } catch (SQLException e) {
            System.err.println("[MedStock DB Error] Failed to establish database connection to: " + url + " as user: " + user);
            throw e;
        }
    }

    public static String getDbUrl() {
        return url;
    }

    public static String getDbUser() {
        return user;
    }
}
