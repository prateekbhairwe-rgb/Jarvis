"""
AI Brain for JARVIS - Handles AI processing with Gemini
"""
import base64
from google import genai
from google.genai import types
from PIL import Image
import io
from config import GEMINI_API_KEY, GEMINI_MODEL, MAX_RESPONSE_LENGTH, CONVERSATION_MEMORY_SIZE

class AIBrain:
    def __init__(self):
        self.client = genai.Client(api_key=GEMINI_API_KEY)
        self.conversation_history = []
        
    def generate_response(self, prompt, stream=False):
        """Generate AI response from text prompt"""
        try:
            contents = [
                types.Content(
                    role="user",
                    parts=[types.Part.from_text(text=prompt)],
                ),
            ]
            
            config = types.GenerateContentConfig(
                response_mime_type="text/plain",
                system_instruction="You are JARVIS, an advanced AI assistant. Be helpful, concise, and intelligent. Keep responses under 50 words unless asked for details."
            )
            
            if stream:
                response = ""
                for chunk in self.client.models.generate_content_stream(
                    model=GEMINI_MODEL,
                    contents=contents,
                    config=config,
                ):
                    response += chunk.text
                return response
            else:
                response = self.client.models.generate_content(
                    model=GEMINI_MODEL,
                    contents=contents,
                    config=config,
                )
                return response.text
                
        except Exception as e:
            print(f"AI Error: {e}")
            return "I encountered an error processing that request."
    
    def analyze_image(self, image_path, question="What do you see in this image?"):
        """Analyze image with AI vision"""
        try:
            # Read and encode image
            with open(image_path, 'rb') as f:
                image_data = f.read()
            
            # Create multimodal content
            contents = [
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_text(text=question),
                        types.Part.from_bytes(
                            data=image_data,
                            mime_type="image/jpeg"
                        ),
                    ],
                ),
            ]
            
            config = types.GenerateContentConfig(
                response_mime_type="text/plain",
                system_instruction="You are JARVIS with vision capabilities. Describe what you see clearly and concisely."
            )
            
            response = self.client.models.generate_content(
                model=GEMINI_MODEL,
                contents=contents,
                config=config,
            )
            
            return response.text
            
        except Exception as e:
            print(f"Vision AI Error: {e}")
            return "I couldn't analyze that image."
    
    def analyze_frame(self, frame, question="What do you see?"):
        """Analyze a cv2 frame (numpy array)"""
        try:
            # Convert frame to PIL Image
            from PIL import Image
            import cv2
            
            # Convert BGR to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(rgb_frame)
            
            # Convert to bytes
            img_byte_arr = io.BytesIO()
            pil_image.save(img_byte_arr, format='JPEG')
            img_byte_arr = img_byte_arr.getvalue()
            
            # Create multimodal content
            contents = [
                types.Content(
                    role="user",
                    parts=[
                        types.Part.from_text(text=question),
                        types.Part.from_bytes(
                            data=img_byte_arr,
                            mime_type="image/jpeg"
                        ),
                    ],
                ),
            ]
            
            config = types.GenerateContentConfig(
                response_mime_type="text/plain",
                system_instruction="You are JARVIS. Describe what you see briefly and clearly."
            )
            
            response = self.client.models.generate_content(
                model=GEMINI_MODEL,
                contents=contents,
                config=config,
            )
            
            return response.text
            
        except Exception as e:
            print(f"Frame Analysis Error: {e}")
            return "I couldn't analyze that frame."
    
    def identify_object(self, image_path):
        """Identify the main object in an image"""
        return self.analyze_image(image_path, "What is the main object in this image? Give a brief, direct answer.")
    
    def detect_intent(self, text):
        """Detect user intent from text"""
        text_lower = text.lower()
        
        # AI query - only when explicitly requested
        if any(phrase in text_lower for phrase in ["ask google", "ask ai", "ask gemini", "google this", "search ai"]):
            return "ai_query"
        
        # Vision intents
        if any(word in text_lower for word in ["what is this", "identify", "what do you see", "look at"]):
            return "vision_query"
        
        if any(word in text_lower for word in ["who is this", "recognize face", "who am i"]):
            return "face_recognition"
        
        if "vision mode" in text_lower or "continuous detection" in text_lower:
            return "vision_mode"
        
        # System control intents
        if any(word in text_lower for word in ["volume", "sound"]):
            return "volume_control"
        
        if any(word in text_lower for word in ["brightness", "screen", "dim", "bright"]):
            return "brightness_control"
        
        if "open" in text_lower and any(word in text_lower for word in ["app", "application", "program"]):
            return "open_app"
        
        if any(word in text_lower for word in ["battery", "system info", "cpu", "memory"]):
            return "system_info"
        
        # Web intents
        if "google search" in text_lower or "search for" in text_lower:
            return "web_search"
        
        if "youtube" in text_lower or "play music" in text_lower:
            return "youtube"
        
        if "open" in text_lower and any(word in text_lower for word in ["google", "website", "browser"]):
            return "open_website"
        
        # Unknown command - don't use AI
        return "unknown_command"
    
    def add_to_memory(self, user_input, assistant_response):
        """Add exchange to conversation memory"""
        self.conversation_history.append({
            "user": user_input,
            "assistant": assistant_response
        })
        
        # Keep only recent history
        if len(self.conversation_history) > CONVERSATION_MEMORY_SIZE:
            self.conversation_history.pop(0)
    
    def get_context_aware_response(self, prompt):
        """Generate response with conversation context"""
        if not self.conversation_history:
            return self.generate_response(prompt)
        
        # Build context
        context = "Previous conversation:\n"
        for exchange in self.conversation_history[-3:]:  # Last 3 exchanges
            context += f"User: {exchange['user']}\nJARVIS: {exchange['assistant']}\n"
        
        context += f"\nCurrent question: {prompt}"
        
        response = self.generate_response(context)
        self.add_to_memory(prompt, response)
        
        return response

if __name__ == "__main__":
    # Test AI brain
    brain = AIBrain()
    
    print("Testing text generation...")
    response = brain.generate_response("What is artificial intelligence?")
    print(f"Response: {response}")
    
    print("\nTesting intent detection...")
    intents = [
        "What is this?",
        "Increase volume",
        "Open Chrome",
        "Ask Google what's the weather?"
    ]
    
    for text in intents:
        intent = brain.detect_intent(text)
        print(f"'{text}' -> {intent}")
