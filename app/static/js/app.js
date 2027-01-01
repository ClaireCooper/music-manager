const form = document.getElementById("upload-form");
const fileInput = document.getElementById("file-input");
const status = document.getElementById("upload-status");


form.addEventListener("submit", async (event) => {

    event.preventDefault();

    const file = fileInput.files[0];

    if (!file) {
        status.textContent = "Please select a file.";
        return;
    }

    status.textContent = "Uploading...";

    const formData = new FormData();

    formData.append("file", file);

    try {

        const response = await fetch("/api/uploads/", {
            method: "POST", body: formData
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || "Upload failed");
        }

        const result = await response.json();

        status.textContent = `Successfully uploaded ${result.filename}`;

        fileInput.value = "";

    } catch (error) {

        status.textContent = error.message;

    }

});