from flask import Flask, request, render_template, redirect, url_for, session, jsonify
from ultralytics import YOLO
import os
import cv2
import uuid
import google.generativeai as genai

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Required for session management

# Configure upload folder and allowed extensions
UPLOAD_FOLDER = 'static/uploads'
RESULT_FOLDER = 'static/results'
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png'}

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['RESULT_FOLDER'] = RESULT_FOLDER

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

# Load the YOLO model
yolo_model = YOLO("best.pt")

# Configure Gemini API
API_KEY = "AIzaSyBr9a-MFAUeCHrgZxBwcSrigPMalvdhS0w"
genai.configure(api_key=API_KEY)
genai_model = genai.GenerativeModel("gemini-1.5-flash")  # Corrected model name

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_food_suggestions(food_name):
    prompt = f"""
    Provide a brief description of {food_name}, including:
    - A short overview of the food.
    - Approximate calorie content per typical serving (e.g., 100g or one portion).
    - Key health benefits.
    Keep the response concise, under 200 words, and format it clearly.
    """
    try:
        response = genai_model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating suggestions: {str(e)}"

@app.route('/')
def landing():
    return render_template('landing.html')

@app.route('/upload-page')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return redirect(request.url)
    file = request.files['file']
    if file.filename == '':
        return redirect(request.url)
    if file and allowed_file(file.filename):
        # Save the uploaded image
        filename = str(uuid.uuid4()) + '.' + file.filename.rsplit('.', 1)[1].lower()
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Perform detection
        results = yolo_model.predict(filepath, save=False, imgsz=640, conf=0.25)

        # Save the annotated image
        result_filename = 'result_' + filename
        result_filepath = os.path.join(app.config['RESULT_FOLDER'], result_filename)
        detected_food = None
        for result in results:
            annotated_image = result.plot()  # Get annotated image with bounding boxes
            cv2.imwrite(result_filepath, annotated_image)  # Save the result

            # Extract detected food class (assuming single primary detection)
            if result.boxes and len(result.boxes.cls) > 0:
                class_id = int(result.boxes.cls[0])  # Get the class ID of the first detection
                detected_food = result.names.get(class_id, "Unknown")  # Get class name from YOLO model

        # Get AI suggestions for the detected food
        ai_suggestions = get_food_suggestions(detected_food) if detected_food else "No food detected."

        # Extract detection details
        detection_details = {
            'boxes': str(result.boxes) if result.boxes is not None else "None",
            'masks': str(result.masks) if result.masks is not None else "None",
            'probs': str(result.probs) if result.probs is not None else "None",
            'detected_food': detected_food if detected_food else "None"
        }

        # Initialize chat history in session
        session['chat_history'] = []

        return render_template('result.html', 
                             image_url=url_for('static', filename=f'results/{result_filename}'),
                             detections=detection_details,
                             ai_suggestions=ai_suggestions)
    return redirect(url_for('index'))

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({'response': 'No message provided.'})

    # Retrieve chat history from session
    chat_history = session.get('chat_history', [])

    # System prompt for topic restriction and human-like conversation
    system_prompt = """
    You are a friendly, conversational assistant that talks like a real human. 
    You only respond to queries related to food, calories, and food ingredients. 
    If the query is not related to these topics, politely say: "Sorry, I can only chat about food, calories, and ingredients!"
    Keep responses natural, engaging, and concise.
    """

    # Build the full prompt with history
    full_prompt = system_prompt + "\n\n" + "\n".join([f"User: {msg['user']}\nAssistant: {msg['assistant']}" for msg in chat_history]) + f"\nUser: {user_message}\nAssistant:"

    try:
        response = genai_model.generate_content(full_prompt)
        assistant_response = response.text.strip()
    except Exception as e:
        assistant_response = f"Error: {str(e)}"

    # Update chat history
    chat_history.append({'user': user_message, 'assistant': assistant_response})
    session['chat_history'] = chat_history

    return jsonify({'response': assistant_response})

if __name__ == '__main__':
    app.run(debug=True)