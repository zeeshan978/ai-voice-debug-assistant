<<<<<<< HEAD
# ⚡ AI Voice Debug Assistant

An AI-powered debugging tool that converts programming errors into simple explanations and voice output.

---

## 🚀 Features

- 🧠 AI error analysis using Ollama (gemma:2b)
- 🔊 Converts errors into voice using gTTS
- 📸 Screenshot-based code analysis (OCR)
- 📝 Text-based code debugging
- 💻 Clean web interface

---

## 🛠️ Tech Stack

- Python (Flask)
- Ollama (gemma:2b)
- gTTS
- pytesseract
- HTML, CSS, JavaScript

---

## 📁 Project Structure

ai-voice-debug-assistant/
│
├── backend/
│   ├── app.py
│   └── screenshot_analyzer.py
│
├── frontend/
│   ├── index.html
│   └── script.js
│
├── uploads/
├── outputs/
├── requirements.txt

---

## ⚙️ Installation

### 1. Clone repo

git clone https://github.com/YOUR_USERNAME/ai-voice-debug-assistant.git  
cd ai-voice-debug-assistant  

---

### 2. Install dependencies

pip install -r requirements.txt  

---

### 3. Install Ollama

Download: https://ollama.com  

---

### 4. Run model

IMPORTANT: Free RAM first

setx OLLAMA_NO_GPU 1  
ollama run gemma:2b  

---

### 5. Install Tesseract

Download: https://github.com/tesseract-ocr/tesseract  

Update path in:

backend/screenshot_analyzer.py  

Example:

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

---

## ▶️ Run Project

cd backend  
python app.py  

Open:

frontend/index.html  

---

## 🧪 Usage

TEXT:
- Paste code → Analyze → Get explanation + voice  

IMAGE:
- Upload screenshot → Analyze → Get explanation + voice  

---

## ⚠️ Notes

- Requires ~5GB free RAM for gemma:2b  
- First run may be slow  
- Close background apps if error occurs  

---

## 👨‍💻 Author

Abdul Zeeshan  
abdulzeeshan358@gmail.com  
9705650416  
Instagram: @_zeeshan_abdul_

---

## ⭐ Star this repo if you like it!
=======
# ai-voice-debug-assistant
An AI-powered debugging tool that converts programming errors into simple explanations and voice output.
>>>>>>> 0a4f6a0a5fafebbfec026ee08957d3d030c56a02
