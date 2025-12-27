"""
Configuration file for JARVIS Assistant
"""
import os

# API Configuration
GEMINI_API_KEY = "AIzaSyDlQ4zs4aIxwMyfaW5Gbu6zwp68LgeUDQM"
GEMINI_MODEL = "gemini-2.5-flash"

# Voice Configuration
VOICE_RATE = 175  # Speech rate
VOICE_VOLUME = 0.9  # Volume (0.0 to 1.0)
WAKE_WORD = "jarvis"  # Wake word to activate

# Vision Configuration
CAMERA_INDEX = 0
VISION_CONFIDENCE_THRESHOLD = 0.5
FACE_DETECTION_ENABLED = True
OBJECT_DETECTION_ENABLED = True

# System Configuration
ENABLE_SYSTEM_CONTROL = True
ENABLE_FILE_OPERATIONS = True

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "models")

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = os.path.join(BASE_DIR, "jarvis.log")

# Response Configuration
MAX_RESPONSE_LENGTH = 200  # Max words in AI response
CONVERSATION_MEMORY_SIZE = 10  # Number of previous exchanges to remember
