// Form validation
function validateForm() {
    let inputs = document.querySelectorAll("input, textarea");
    for (let i = 0; i < inputs.length; i++) {
        if (inputs[i].value.trim() === "") {
            alert("Please fill all fields");
            return false;
        }
    }
    return true;
}

// Confirmation before actions
function confirmAction(msg) {
    return confirm(msg);
}
