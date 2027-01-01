const form = document.getElementById("upload-form");
const fileInput = document.getElementById("file-input");
const status = document.getElementById("upload-status");
const appRoot = document
    .querySelector('meta[name="app-root"]')
    .content
    .replace(/\/$/, "");

form.addEventListener("submit", async (event) => {

    event.preventDefault();

    const files = fileInput.files;

    if (!files) {
        status.textContent = "Please select files.";
        return;
    }

    status.textContent = "Uploading...";

    const formData = new FormData();

    for (var x = 0; x < files.length; x++) {
        formData.append("files", files[x]);
    }

    try {

        const response = await fetch(`${appRoot}/api/uploads/`, {
            method: "POST", body: formData
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || "Upload failed");
        }

        const result = await response.json();
        const filenames = result.map(resp => resp.filename).join("\n");

        status.style.whiteSpace = 'pre-line';
        status.textContent = `Successfully uploaded:\n${filenames}`;

        fileInput.value = "";

    } catch (error) {

        status.textContent = error.message;

    }

});