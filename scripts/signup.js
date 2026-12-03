
const signupForm = document.querySelector(".signup-card");

signupForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    // Get form values
    const name = signupForm.querySelector('[name="name"]').value.trim();
    const studentId = signupForm.querySelector('[name="id"]').value.trim();
    const role = signupForm.querySelector('[name="role"]').value;
    const email = signupForm.querySelector('[name="email"]').value.trim();
    const password = signupForm.querySelector('[name="password"]').value;
    const confirmPassword = signupForm.querySelector('[name="confirm-password"]').value;
    const terms = signupForm.querySelector('[name="terms"]').checked;

    // Validate required fields
    if (!name || !studentId || !role || !email || !password) {
        alert("Please fill in all required fields.");
        return;
    }

    // Validate password confirmation
    if (password !== confirmPassword) {
        alert("Passwords do not match!");
        return;
    }

    // Validate password length
    if (password.length < 8 || password.length > 128) {
        alert("Password must contain between 8 and 128 characters!");
        return;
    }

    // Validate terms
    if (!terms) {
        alert("Please accept the Terms and Conditions.");
        return;
    }

    // Validate account role
    const allowedRoles = ["student", "teacher", "assistant"];

    if (!allowedRoles.includes(role)) {
        alert("Invalid account type.");
        return;
    }

    // Disable submit button during registration
    const submitButton = signupForm.querySelector('[type="submit"]');
    const originalText = submitButton ? submitButton.textContent : "";

    if (submitButton) {
        submitButton.disabled = true;
        submitButton.textContent = "Creating Account...";
    }

    try {

        // Connect to FastAPI backend
        const response = await fetch("http://127.0.0.1:8000/signup", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                full_name: name,
                email: email,
                password: password,
                role: role
            })
        });

        // Read backend response
        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Registration failed. Please try again."
            );
        }

        // Successful registration
        alert(
            role === "student"
                ? "Student account created successfully!"
                : "Registration successful! Your account is waiting for admin approval."
        );

        console.log("Registration successful:", {
            id: data.id,
            name: data.full_name,
            email: data.email,
            role: data.role,
            status: data.account_status
        });

        // Redirect to login page
        window.location.href = "login.html";

    } catch (error) {

        console.error("Signup error:", error);

        alert(error.message || "Unable to connect to the server.");

    } finally {

        // Re-enable submit button
        if (submitButton) {
            submitButton.disabled = false;
            submitButton.textContent = originalText;
        }
    }
});
