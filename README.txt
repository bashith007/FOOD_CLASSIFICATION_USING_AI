# 🍽️ Food Detection & AI-Powered Analysis

This project is a **Flask web application** that uses a **YOLO object detection model** and **Google Gemini AI** to detect food items from images and provide **calorie estimates, health benefits, and descriptions**.  
It also includes a **chatbot** that answers questions only about food, calories, and ingredients in a **human-like conversational style**.

---

## 🚀 Features
- 📂 Upload food images for detection.
- 🤖 **YOLO model** detects food items and highlights them with bounding boxes.
- 🧠 **Google Gemini AI** generates:
  - Food description
  - Approximate calorie content
  - Health benefits
- 💬 Integrated chatbot:
  - Only responds to **food, calories, and ingredients** queries.
  - Keeps context with **chat history**.
- 📸 Saves both the original and annotated images.

---

## 🛠️ Tech Stack
- **Backend:** Flask (Python)
- **Computer Vision:** [Ultralytics YOLO](https://docs.ultralytics.com/)
- **Generative AI:** Google Gemini API
- **Frontend:** HTML, CSS, Jinja Templates
- **Image Processing:** OpenCV
- **Session Management:** Flask Session

---

## 📂 Project Structure
```
food-detection-app/
│── app.py                # Main Flask application
│── templates/
│   ├── landing.html      # Landing page
│   ├── index.html        # Upload page
│   ├── result.html       # Detection + Suggestions page
│── static/
│   ├── uploads/          # Stores uploaded images
│   ├── results/          # Stores YOLO-annotated result images
│── best.pt               # YOLO trained model
│── requirements.txt      # Dependencies
│── README.md             # Project Documentation
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/food-detection-app.git
cd food-detection-app
```

### 2️⃣ Create Virtual Environment & Install Dependencies
```bash
python -m venv venv
source venv/bin/activate   # On macOS/Linux
venv\Scripts\activate      # On Windows

pip install -r requirements.txt
```

### 3️⃣ Add Your API Key
Open `app.py` and replace with your **Gemini API key**:
```python
API_KEY = "your_google_gemini_api_key"
```

### 4️⃣ Run the Flask App
```bash
python app.py
```

The app will start at:  
👉 `http://127.0.0.1:5000/`

---

## 📌 Usage
1. Go to the **Upload Page** (`/upload-page`)  
2. Upload a food image.  
3. YOLO will detect food and save annotated results.  
4. Gemini AI will provide **calorie info & health benefits**.  
5. Use the **chatbot** (`/chat`) to ask food-related questions.  

---

## 📷 Example Workflow
- Upload `pizza.jpg`  
- YOLO detects **Pizza** 🍕  
- Gemini AI responds with:  
  - 🍕 *Pizza is an Italian dish made of dough, cheese, and toppings.*  
  - ⚡ *Approx. 266 calories per slice.*  
  - 💚 *Rich in carbs and protein, but can be high in fat and sodium.*  
- Chatbot allows follow-up questions like:  
  - "How many calories in a burger?"  
  - "Is rice healthy?"  

---

## 📦 Requirements
Add these in `requirements.txt`:
```
flask
ultralytics
opencv-python
google-generativeai
```

---

## 🔮 Future Improvements
- Support **multiple food detections** per image.  
- Add **nutrition database integration** for more accurate calorie counts.  
- Improve chatbot memory with **database persistence**.  
- Deploy on **Heroku / AWS / GCP**.  

---

## 📝 License
This project is licensed under the **MIT License** – free to use and modify.
