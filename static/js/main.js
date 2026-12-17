

function showLogin() {
    document.getElementById("loginForm").classList.remove("hidden");
    document.getElementById("registerForm").classList.add("hidden");

    document.getElementById("loginTab").classList.add("active");
    document.getElementById("registerTab").classList.remove("active");
}

function showRegister() {
    document.getElementById("registerForm").classList.remove("hidden");
    document.getElementById("loginForm").classList.add("hidden");

    document.getElementById("registerTab").classList.add("active");
    document.getElementById("loginTab").classList.remove("active");
}

function toggleEdit() {
    const display = document.getElementById("profileDisplay");
    const editForm = document.getElementById("profileEditForm");

    if (!display || !editForm) {
        return;
    }

    const isEditing = !editForm.classList.contains("hidden");

    if (isEditing) {
        editForm.classList.add("hidden");
        display.classList.remove("hidden");
    } else {
        display.classList.add("hidden");
        editForm.classList.remove("hidden");
    }
}

document.addEventListener("DOMContentLoaded", function () {

    const progressBar = document.querySelector(".progress-fill");

    if (progressBar) {
        const progress = parseInt(progressBar.dataset.progress) || 0;

        progressBar.style.width = Math.max(0, Math.min(progress, 100)) + "%";
    }

});
