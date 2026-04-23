// Preview uploaded image
function previewFile() {
    const preview = document.getElementById("previewImage");
    const file = document.getElementById("imageInput").files[0];

    if (file) {
        preview.src = URL.createObjectURL(file);
        preview.style.display = "block";
    }
}

// Send image to backend
function predictDisease() {
    const fileInput = document.getElementById("imageInput");
    const resultText = document.getElementById("result");

    // Check if file selected
    if (!fileInput.files[0]) {
        alert("Please upload an image first!");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    // Show loading state
    resultText.innerText = "🔍 Analyzing leaf... Please wait";

    fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        body: formData
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Server error");
        }
        return response.json();
    })
    .then(data => {
        // Display result nicely
        resultText.innerHTML = `
            🌿 <strong>Plant:</strong> ${data.plant} <br>
            🦠 <strong>Disease:</strong> ${data.disease}
        `;
    })
    .catch(error => {
        console.error("Error:", error);
        resultText.innerText = "❌ Error: Could not connect to server";
    });
}