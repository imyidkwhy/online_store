document.body.addEventListener("htmx:afterSwap", (e) => {
    if (e.detail.target.id === "dialog") {
        const modalElement = document.getElementById("modal");
        const modal = new bootstrap.Modal(modalElement);
        modal.show();
    }
});

document.body.addEventListener("productListChanged", () => {
    const modalElement = document.getElementById("modal");
    const modalInstance = bootstrap.Modal.getInstance(modalElement);
    if (modalInstance) {
        modalInstance.hide();
    }
});