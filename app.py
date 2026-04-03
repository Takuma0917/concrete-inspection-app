# Concrete Quality Inspection Web App
# Backend: FastAPI + simple AI placeholder (can be replaced with real model)
# Frontend: HTML + JS (camera + upload)

from fastapi import FastAPI, File, UploadFile
from fastapi.responses import HTMLResponse
import uvicorn
import random

app = FastAPI()

# --- Dummy AI model (replace with real ML model later) ---
def analyze_image(file_bytes):
    # Simulated probabilities
    return {
        "crack": round(random.uniform(0, 1), 2),
        "chip": round(random.uniform(0, 1), 2),
        "color_irregularity": round(random.uniform(0, 1), 2)
    }

@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
<title>Concrete Quality Checker</title>
</head>
<body>
<h2>Concrete Quality Inspection</h2>

<input type="file" id="fileInput" accept="image/*" />
<button onclick="uploadFile()">Upload</button>

<br><br>
<video id="camera" width="300" autoplay></video>
<br>
<button onclick="capturePhoto()">Capture</button>
<canvas id="canvas" style="display:none;"></canvas>

<h3>Result:</h3>
<pre id="result"></pre>

<script>
const video = document.getElementById('camera');

// Start camera
navigator.mediaDevices.getUserMedia({ video: true })
  .then(stream => { video.srcObject = stream; });

function uploadFile() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];
    sendToServer(file);
}

function capturePhoto() {
    const canvas = document.getElementById('canvas');
    const context = canvas.getContext('2d');
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    context.drawImage(video, 0, 0);

    canvas.toBlob(blob => {
        sendToServer(blob);
    }, 'image/jpeg');
}

function sendToServer(file) {
    const formData = new FormData();
    formData.append('file', file);

    fetch('/analyze', {
        method: 'POST',
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById('result').textContent = JSON.stringify(data, null, 2);
    });
}
</script>

</body>
</html>
"""

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):
    contents = await file.read()
    result = analyze_image(contents)
    return result

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
