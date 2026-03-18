// 🎯 Typing effect (clean + professional)
function typeText(element, text) {
    element.innerText = "";
    let i = 0;

    function typing() {
        if (i < text.length) {
            element.innerText += text.charAt(i);
            i++;
            setTimeout(typing, 5);
        }
    }

    typing();
}


// 📝 TEXT ANALYSIS
async function analyzeCode() {
    const code = document.getElementById("codeInput").value;

    if (!code) {
        alert("Paste code first");
        return;
    }

    const status = document.getElementById("statusText");
    const output = document.getElementById("explanation");

    status.innerText = "Analyzing...";

    try {
        const res = await fetch("http://127.0.0.1:5000/analyze-text", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ code: code })
        });

        const data = await res.json();

        typeText(output, data.result);

        status.innerText = "Completed";

        // 🎧 Audio handling
        if (data.audio) {
            document.getElementById("audioPlayer").src =
                data.audio + "?t=" + new Date().getTime();
        } else {
            document.getElementById("audioPlayer").src = "";
        }

    } catch (err) {
        console.error(err);
        status.innerText = "Error occurred";
        alert("Error in text analysis");
    }
}


// 📸 IMAGE ANALYSIS
async function analyzeImage() {
    const fileInput = document.getElementById("imageInput");
    const file = fileInput.files[0];

    if (!file) {
        alert("Select an image first");
        return;
    }

    const status = document.getElementById("statusText");
    const output = document.getElementById("explanation");

    status.innerText = "Analyzing image...";

    const formData = new FormData();
    formData.append("image", file);

    try {
        const res = await fetch("http://127.0.0.1:5000/analyze-image", {
            method: "POST",
            body: formData
        });

        const data = await res.json();

        typeText(output, data.result);

        status.innerText = "Completed";

        // 🎧 Audio handling
        if (data.audio) {
            document.getElementById("audioPlayer").src =
                data.audio + "?t=" + new Date().getTime();
        } else {
            document.getElementById("audioPlayer").src = "";
        }

    } catch (err) {
        console.error(err);
        status.innerText = "Error occurred";
        alert("Error in image analysis");
    }
}