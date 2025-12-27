"""
Voice Engine for JARVIS - Handles speech recognition and text-to-speech
"""
import pyttsx3
import speech_recognition as sr
import threading
from config import VOICE_RATE, VOICE_VOLUME, WAKE_WORD

class VoiceEngine:
    def __init__(self):
        # Initialize TTS engine
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', VOICE_RATE)
        self.engine.setProperty('volume', VOICE_VOLUME)
        
        # Initialize speech recognizer
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 4000
        self.recognizer.dynamic_energy_threshold = True
        
        self.is_listening = False
        
    def speak(self, text, async_mode=False):
        """Convert text to speech"""
        if async_mode:
            threading.Thread(target=self._speak_sync, args=(text,), daemon=True).start()
        else:
            self._speak_sync(text)
    
    def _speak_sync(self, text):
        """Synchronous speech"""
        try:
            print(f"🗣️  JARVIS: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"Speech error: {e}")
    
    def listen(self, timeout=5, phrase_time_limit=10):
        """Listen for voice input"""
        try:
            with sr.Microphone() as source:
                print("🎤 Listening...")
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                
                # Listen for audio
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
                
                # Recognize speech
                text = self.recognizer.recognize_google(audio)
                print(f"👤 You: {text}")
                return text.lower()
                
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
            return None
        except Exception as e:
            print(f"Error: {e}")
            return None
    
    def listen_for_wake_word(self):
        """Listen for wake word activation"""
        print(f"💤 Waiting for wake word '{WAKE_WORD}'...")
        while True:
            text = self.listen(timeout=10)
            if text and WAKE_WORD in text:
                self.speak("Yes, I'm listening")
                return True
    
    def continuous_listen(self, callback):
        """Continuous listening mode with callback"""
        self.is_listening = True
        while self.is_listening:
            text = self.listen()
            if text:
                callback(text)
    
    def stop_listening(self):
        """Stop continuous listening"""
        self.is_listening = False

if __name__ == "__main__":
    # Test voice engine
    voice = VoiceEngine()
    voice.speak("Voice engine initialized successfully")
    
    text = voice.listen()
    if text:
        voice.speak(f"You said: {text}")
