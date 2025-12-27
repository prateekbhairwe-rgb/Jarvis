"""
Vision Engine for JARVIS - Handles computer vision and object detection
"""
import cv2
from PIL import Image
import numpy as np
import threading
import time
from config import CAMERA_INDEX, VISION_CONFIDENCE_THRESHOLD

class VisionEngine:
    def __init__(self):
        self.camera = None
        self.is_active = False
        self.current_frame = None
        self.detected_objects = []
        
        # Initialize face detection with OpenCV Haar Cascade
        try:
            # Load pre-trained face detection model
            self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            self.face_detection_available = True
            print("✅ Face detection initialized")
        except Exception as e:
            print(f"⚠️  Face detection not available: {e}")
            self.face_detection_available = False
    
    def start_camera(self):
        """Start camera capture"""
        if self.camera is None:
            self.camera = cv2.VideoCapture(CAMERA_INDEX)
            self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        return self.camera.isOpened()
    
    def stop_camera(self):
        """Stop camera capture"""
        if self.camera:
            self.camera.release()
            self.camera = None
        cv2.destroyAllWindows()
    
    def capture_frame(self):
        """Capture a single frame from camera"""
        if not self.start_camera():
            return None
        
        ret, frame = self.camera.read()
        if ret:
            self.current_frame = frame
            return frame
        return None
    
    def detect_faces(self, frame=None):
        """Detect faces in frame using OpenCV"""
        if not self.face_detection_available:
            return []
        
        if frame is None:
            frame = self.capture_frame()
        
        if frame is None:
            return []
        
        # Convert to grayscale for face detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces_detected = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        
        faces = []
        h, w = frame.shape[:2]
        for (x, y, width, height) in faces_detected:
            faces.append({
                'confidence': 0.9,  # OpenCV doesn't provide confidence, using default
                'bbox': (x/w, y/h, width/w, height/h)  # Normalized coordinates
            })
        
        return faces
    
    def analyze_scene(self, frame=None):
        """Analyze the current scene"""
        if frame is None:
            frame = self.capture_frame()
        
        if frame is None:
            return "Cannot access camera"
        
        # Detect faces
        faces = self.detect_faces(frame)
        
        # Basic scene analysis
        height, width = frame.shape[:2]
        avg_brightness = np.mean(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY))
        
        description = []
        
        if faces:
            description.append(f"I can see {len(faces)} face(s)")
        
        if avg_brightness < 50:
            description.append("The scene is quite dark")
        elif avg_brightness > 200:
            description.append("The scene is very bright")
        
        # Detect dominant colors
        pixels = frame.reshape(-1, 3)
        avg_color = np.mean(pixels, axis=0)
        
        if avg_color[2] > avg_color[0] and avg_color[2] > avg_color[1]:
            description.append("with reddish tones")
        elif avg_color[1] > avg_color[0] and avg_color[1] > avg_color[2]:
            description.append("with greenish tones")
        elif avg_color[0] > avg_color[1] and avg_color[0] > avg_color[2]:
            description.append("with bluish tones")
        
        return " ".join(description) if description else "I can see the scene but cannot identify specific objects"
    
    def show_camera_feed(self, duration=5, detect_faces=True):
        """Show camera feed with optional face detection"""
        if not self.start_camera():
            return "Cannot access camera"
        
        print(f"📷 Showing camera feed for {duration} seconds...")
        start_time = time.time()
        
        while time.time() - start_time < duration:
            ret, frame = self.camera.read()
            if not ret:
                break
            
            if detect_faces and self.face_detection_available:
                # Detect faces using OpenCV
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces_detected = self.face_cascade.detectMultiScale(
                    gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
                )
                
                # Draw rectangles around faces
                for (x, y, w, h) in faces_detected:
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.putText(frame, "Face", (x, y - 10), 
                              cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            
            cv2.imshow('JARVIS Vision', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cv2.destroyAllWindows()
        return "Camera feed closed"
    
    def continuous_detection(self, callback, duration=10):
        """Continuous object detection with callback"""
        if not self.start_camera():
            return
        
        print(f"🔍 Starting continuous detection for {duration} seconds...")
        start_time = time.time()
        last_detection_time = 0
        
        while time.time() - start_time < duration:
            ret, frame = self.camera.read()
            if not ret:
                continue
            
            # Detect faces every 2 seconds
            if time.time() - last_detection_time > 2:
                faces = self.detect_faces(frame)
                
                if faces:
                    callback(f"Detected {len(faces)} face(s)")
                
                last_detection_time = time.time()
            
            # Show frame
            cv2.imshow('JARVIS Continuous Detection', frame)
            
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cv2.destroyAllWindows()
    
    def capture_and_save(self, filename="capture.jpg"):
        """Capture and save current frame"""
        frame = self.capture_frame()
        if frame is not None:
            cv2.imwrite(filename, frame)
            return filename
        return None

if __name__ == "__main__":
    # Test vision engine
    vision = VisionEngine()
    
    print("Testing face detection...")
    faces = vision.detect_faces()
    print(f"Detected {len(faces)} faces")
    
    print("\nAnalyzing scene...")
    description = vision.analyze_scene()
    print(description)
    
    vision.stop_camera()
