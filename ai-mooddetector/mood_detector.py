import cv2
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS
import base64
from PIL import Image
import io
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

class MoodDetector:
    def __init__(self):
        # Load face cascade for face detection
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        # Emotion labels matching your contract enum
        self.emotion_labels = ['ANGRY', 'HAPPY', 'NEUTRAL', 'SAD', 'SURPRISED']
        
        # For demo purposes, we'll simulate emotion detection
        # In production, load a real emotion detection model here
        logger.info("MoodDetector initialized")
    
    def detect_faces(self, image):
        """Detect faces in the image"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray, 
            scaleFactor=1.1, 
            minNeighbors=5, 
            minSize=(30, 30)
        )
        return faces
    
    def extract_face_features(self, image, face_coords):
        """Extract face region for emotion analysis"""
        x, y, w, h = face_coords
        face_roi = image[y:y+h, x:x+w]
        
        # Resize face for processing
        face_resized = cv2.resize(face_roi, (48, 48))
        face_gray = cv2.cvtColor(face_resized, cv2.COLOR_BGR2GRAY)
        
        return face_gray
    
    def predict_emotion(self, face_image):
        """
        Predict emotion from face image
        In production, replace this with a real emotion detection model
        """
        # Simulate emotion detection with realistic probabilities
        # You can replace this with actual model inference
        emotions_prob = {
            'HAPPY': np.random.uniform(0.1, 0.9),
            'SAD': np.random.uniform(0.05, 0.7),
            'ANGRY': np.random.uniform(0.05, 0.6),
            'SURPRISED': np.random.uniform(0.05, 0.8),
            'NEUTRAL': np.random.uniform(0.2, 0.8)
        }
        
        # Get dominant emotion
        predicted_emotion = max(emotions_prob, key=emotions_prob.get)
        confidence = emotions_prob[predicted_emotion]
        
        return predicted_emotion, confidence, emotions_prob
    
    def analyze_mood(self, image):
        """Main function to analyze mood from image"""
        try:
            faces = self.detect_faces(image)
            
            if len(faces) == 0:
                return {
                    "face_detected": False,
                    "emotion": "NEUTRAL",
                    "confidence": 0.0,
                    "message": "No face detected"
                }
            
            # Use the largest face detected
            largest_face = max(faces, key=lambda face: face[2] * face[3])
            
            # Extract face features
            face_features = self.extract_face_features(image, largest_face)
            
            # Predict emotion
            emotion, confidence, all_emotions = self.predict_emotion(face_features)
            
            return {
                "face_detected": True,
                "emotion": emotion,
                "confidence": float(confidence),
                "all_emotions": {k: float(v) for k, v in all_emotions.items()},
                "face_count": len(faces),
                "message": f"Detected {emotion} with {confidence:.2%} confidence"
            }
            
        except Exception as e:
            logger.error(f"Error analyzing mood: {str(e)}")
            return {
                "face_detected": False,
                "emotion": "NEUTRAL",
                "confidence": 0.0,
                "error": str(e),
                "message": "Error processing image"
            }

# Initialize detector
detector = MoodDetector()

@app.route('/detect_mood', methods=['POST'])
def detect_mood():
    try:
        # Get image data from request
        data = request.json
        if not data or 'image' not in data:
            return jsonify({
                "error": "No image provided",
                "emotion": "NEUTRAL",
                "confidence": 0.0,
                "face_detected": False
            }), 400
        
        # Decode base64 image
        image_data = data['image']
        if ',' in image_data:
            image_data = image_data.split(',')[1]  # Remove data:image/jpeg;base64,
        
        # Convert base64 to image
        image_bytes = base64.b64decode(image_data)
        pil_image = Image.open(io.BytesIO(image_bytes))
        
        # Convert PIL to OpenCV format
        opencv_image = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
        
        # Analyze mood
        result = detector.analyze_mood(opencv_image)
        
        logger.info(f"Mood detection result: {result['emotion']} ({result['confidence']:.2%})")
        
        return jsonify(result)
    
    except Exception as e:
        logger.error(f"Error in detect_mood endpoint: {str(e)}")
        return jsonify({
            "error": str(e),
            "emotion": "NEUTRAL",
            "confidence": 0.0,
            "face_detected": False,
            "message": "Server error processing image"
        }), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "healthy",
        "message": "Mood detection API is running",
        "version": "1.0.0"
    })

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "message": "Mood Detection API",
        "endpoints": {
            "/detect_mood": "POST - Detect mood from base64 image",
            "/health": "GET - Health check"
        }
    })

if __name__ == '__main__':
    logger.info("Starting Mood Detection API server...")
    app.run(host='0.0.0.0', port=5000, debug=True)
