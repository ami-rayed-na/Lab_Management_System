
const signupForm = document.querySelector(".signup-card");

signupForm.addEventListener("submit", function (event) {
    event.preventDefault();

    // Get form values
    const name = signupForm.querySelector('[name="name"]').value.trim();
    const id = signupForm.querySelector('[name="id"]').value.trim();
    const role = signupForm.querySelector('[name="role"]').value;
    const email = signupForm.querySelector('[name="email"]').value.trim();
    const password = signupForm.querySelector('[name="password"]').value;
    const confirmPassword = signupForm.querySelector('[name="confirm-password"]').value;
    const terms = signupForm.querySelector('[name="terms"]').checked;

    // Password validation
    if (password !== confirmPassword) {
        alert("Passwords do not match!");
        return;
    }

    // Password length validation
    if (password.length < 8) {
        alert("Password must contain at least 8 characters!");
        return;
    }

    // Terms validation
    if (!terms) {
        alert("Please accept the Terms and Conditions.");
        return;
    }

    // Check required information
    if (!name || !id || !role || !email) {
        alert("Please fill in all required fields.");
        return;
    }

    // Success message (frontend demonstration)
    alert("Registration form validated successfully!");

    console.log("User Information:");
    console.log("Name:", name);
    console.log("ID:", id);
    console.log("Role:", role);
    console.log("Email:", email);

});
