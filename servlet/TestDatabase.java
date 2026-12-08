
package servlet;

import java.sql.Connection;

public class TestDatabase {

    public static void main(String[] args) {

        try (Connection con =
                 DatabaseConnection.getConnection()) {

            System.out.println(
                "MedStock database connected successfully!"
            );

        } catch (Exception e) {

            System.out.println(
                "Database connection failed!"
            );

            e.printStackTrace();
        }
    }
}
