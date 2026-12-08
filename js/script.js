/**
 * MedStock Pharmacy Management System
 * Common Frontend Script
 */

// Handle login query parameters if loginMessage element is present
document.addEventListener("DOMContentLoaded", function () {
    const loginMessage = document.getElementById("loginMessage");
    if (loginMessage) {
        const params = new URLSearchParams(window.location.search);
        const error = params.get("error");
        const isLogout = params.get("logout");

        if (error === "InvalidCredentials") {
            loginMessage.textContent = "Invalid username or password.";
            loginMessage.style.color = "#dc2626";
            loginMessage.style.display = "block";
        } else if (error === "UsernameRequired") {
            loginMessage.textContent = "Username is required.";
            loginMessage.style.color = "#dc2626";
            loginMessage.style.display = "block";
        } else if (error === "PasswordRequired") {
            loginMessage.textContent = "Password is required.";
            loginMessage.style.color = "#dc2626";
            loginMessage.style.display = "block";
        } else if (error === "DatabaseError") {
            loginMessage.textContent = "Unable to connect to the database. Please try again.";
            loginMessage.style.color = "#dc2626";
            loginMessage.style.display = "block";
        } else if (error === "SessionExpired") {
            loginMessage.textContent = "Your session has expired. Please sign in again.";
            loginMessage.style.color = "#dc2626";
            loginMessage.style.display = "block";
        } else if (isLogout === "true") {
            loginMessage.textContent = "You have been logged out successfully.";
            loginMessage.style.color = "#16a34a";
            loginMessage.style.display = "block";
        }
    }
});

/**
 * Global helper for API calls
 */
async function apiRequest(endpoint, options = {}) {
    const res = await fetch(endpoint, options);
    if (res.status === 401) {
        window.location.href = "login.html?error=SessionExpired";
        return null;
    }
    return res;
}