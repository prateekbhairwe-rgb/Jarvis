"""
JARVIS - Epic AI Assistant
Main orchestrator that brings all modules together
"""
import sys
import time
from voice_engine import VoiceEngine
from vision_engine import VisionEngine
from ai_brain import AIBrain
from system_control import SystemControl
from config import WAKE_WORD

class JARVIS:
    def __init__(self):
        print("🤖 Initializing JARVIS...")
        
        # Initialize all engines
        self.voice = VoiceEngine()
        self.vision = VisionEngine()
        self.brain = AIBrain()
        self.system = SystemControl()
        
        self.running = False
        
        print("✅ JARVIS initialized successfully!")
    
    def process_command(self, command):
        """Process user command and execute appropriate action"""
        if not command:
            return
        
        # Detect intent
        intent = self.brain.detect_intent(command)
        print(f"🎯 Intent: {intent}")
        
        response = ""
        
        try:
            # Vision commands
            if intent == "vision_query":
                self.voice.speak("Let me take a look", async_mode=True)
                frame = self.vision.capture_frame()
                if frame is not None:
                    analysis = self.brain.analyze_frame(frame, "What is this? Identify the main object or scene.")
                    response = analysis
                    self.vision.stop_camera()
                else:
                    response = "I cannot access the camera"
            
            elif intent == "face_recognition":
                self.voice.speak("Analyzing faces", async_mode=True)
                faces = self.vision.detect_faces()
                if faces:
                    response = f"I detected {len(faces)} face(s) in view"
                else:
                    response = "I don't see any faces"
                self.vision.stop_camera()
            
            elif intent == "vision_mode":
                self.voice.speak("Starting vision mode for 10 seconds")
                
                def detection_callback(msg):
                    print(f"👁️  {msg}")
                
                self.vision.continuous_detection(detection_callback, duration=10)
                response = "Vision mode completed"
            
            # Volume control
            elif intent == "volume_control":
                if "increase" in command or "up" in command or "louder" in command:
                    response = self.system.increase_volume()
                elif "decrease" in command or "down" in command or "lower" in command or "quiet" in command:
                    response = self.system.decrease_volume()
                elif "mute" in command:
                    response = self.system.mute()
                else:
                    # Extract number
                    words = command.split()
                    for word in words:
                        if word.isdigit():
                            response = self.system.set_volume(int(word))
                            break
                    else:
                        current = self.system.get_volume()
                        response = f"Current volume is {current}%"
            
            # Brightness control
            elif intent == "brightness_control":
                if "increase" in command or "up" in command or "brighter" in command:
                    response = self.system.increase_brightness()
                elif "decrease" in command or "down" in command or "dimmer" in command or "dim" in command:
                    response = self.system.decrease_brightness()
                else:
                    # Extract number
                    words = command.split()
                    for word in words:
                        if word.isdigit():
                            response = self.system.set_brightness(int(word))
                            break
                    else:
                        current = self.system.get_brightness()
                        response = f"Current brightness is {current}%"
            
            # Open application
            elif intent == "open_app":
                # Extract app name
                words = command.replace("open", "").replace("application", "").replace("app", "").strip()
                response = self.system.open_application(words)
            
            # System info
            elif intent == "system_info":
                if "battery" in command:
                    response = self.system.get_battery_status()
                elif "cpu" in command:
                    response = self.system.get_cpu_usage()
                elif "memory" in command or "ram" in command:
                    response = self.system.get_memory_usage()
                else:
                    response = self.system.get_system_info()
            
            # Web search
            elif intent == "web_search":
                query = command.replace("google search", "").replace("search for", "").replace("search", "").strip()
                response = self.system.google_search(query)
            
            # YouTube
            elif intent == "youtube":
                if "play music" in command:
                    import random
                    moods = ["Happy", "Study", "Coding", "Relaxing"]
                    query = random.choice(moods) + " Music"
                else:
                    query = command.replace("search on youtube", "").replace("youtube", "").replace("play", "").strip()
                response = self.system.youtube_search(query)
            
            # Open website
            elif intent == "open_website":
                if "google" in command:
                    response = self.system.open_website("google.com")
                else:
                    # Extract URL
                    words = command.replace("open", "").strip()
                    response = self.system.open_website(words)
            
            # AI query - only when explicitly requested
            elif intent == "ai_query":
                # Extract the actual question
                query = command
                for phrase in ["ask google", "ask ai", "ask gemini", "google this", "search ai"]:
                    query = query.replace(phrase, "").strip()
                
                self.voice.speak("Let me ask AI", async_mode=True)
                response = self.brain.get_context_aware_response(query)
            
            # Unknown command - provide help
            else:
                response = "I didn't understand that. Try 'increase volume', 'battery status', 'what is this', or say 'ask Google' followed by your question."
        
        except Exception as e:
            response = f"I encountered an error: {str(e)}"
            print(f"❌ Error: {e}")
        
        # Speak response
        if response:
            self.voice.speak(response)
    
    def run(self):
        """Main run loop"""
        self.running = True
        
        # Greeting
        self.voice.speak("Hello, I am JARVIS. How can I assist you today?")
        
        print("\n" + "="*60)
        print("🤖 JARVIS is ready!")
        print("="*60)
        print("\n📝 Available Commands:")
        print("  Vision: 'What is this?', 'Who is this?', 'Start vision mode'")
        print("  System: 'Increase volume', 'Set brightness to 80', 'Open Chrome'")
        print("  Info: 'Battery status', 'System info', 'CPU usage'")
        print("  Web: 'Google search AI', 'Search YouTube music', 'Open Google'")
        print("  General: Ask any question!")
        print("  Exit: 'Shutdown', 'Exit', 'Quit'\n")
        
        try:
            while self.running:
                # Listen for command
                command = self.voice.listen(timeout=10)
                
                if command:
                    # Check for exit commands
                    if any(word in command for word in ["shutdown", "exit", "quit", "goodbye"]):
                        self.voice.speak("Goodbye! Shutting down JARVIS.")
                        break
                    
                    # Process command
                    self.process_command(command)
                
        except KeyboardInterrupt:
            print("\n\n⚠️  Interrupted by user")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Cleanup resources"""
        print("\n🧹 Cleaning up...")
        self.vision.stop_camera()
        print("✅ JARVIS shutdown complete")

def main():
    """Main entry point"""
    try:
        jarvis = JARVIS()
        jarvis.run()
    except Exception as e:
        print(f"❌ Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
