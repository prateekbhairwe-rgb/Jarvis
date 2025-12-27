"""
System Control for JARVIS - Handles macOS system operations
"""
import subprocess
import os
import psutil
import webbrowser
import pyautogui

try:
    import screen_brightness_control as sbc
    BRIGHTNESS_AVAILABLE = True
except ImportError:
    BRIGHTNESS_AVAILABLE = False

class SystemControl:
    def __init__(self):
        self.current_volume = self.get_volume()
        self.current_brightness = self.get_brightness()
    
    # Volume Control
    def get_volume(self):
        """Get current system volume (0-100)"""
        try:
            result = subprocess.run(
                ['osascript', '-e', 'output volume of (get volume settings)'],
                capture_output=True, text=True, timeout=1
            )
            return int(result.stdout.strip())
        except:
            return 50
    
    def set_volume(self, level):
        """Set system volume (0-100)"""
        try:
            level = max(0, min(100, int(level)))
            subprocess.run(
                ['osascript', '-e', f'set volume output volume {level}'],
                capture_output=True, timeout=1
            )
            self.current_volume = level
            return f"Volume set to {level}%"
        except Exception as e:
            return f"Failed to set volume: {e}"
    
    def increase_volume(self, amount=10):
        """Increase volume by amount"""
        new_volume = min(100, self.current_volume + amount)
        return self.set_volume(new_volume)
    
    def decrease_volume(self, amount=10):
        """Decrease volume by amount"""
        new_volume = max(0, self.current_volume - amount)
        return self.set_volume(new_volume)
    
    def mute(self):
        """Mute system"""
        return self.set_volume(0)
    
    # Brightness Control
    def get_brightness(self):
        """Get current screen brightness (0-100)"""
        if BRIGHTNESS_AVAILABLE:
            try:
                brightness = sbc.get_brightness()
                if isinstance(brightness, list):
                    return brightness[0] if brightness else 50
                return brightness
            except:
                return 50
        return 50
    
    def set_brightness(self, level):
        """Set screen brightness (0-100)"""
        if BRIGHTNESS_AVAILABLE:
            try:
                level = max(0, min(100, int(level)))
                sbc.set_brightness(level)
                self.current_brightness = level
                return f"Brightness set to {level}%"
            except Exception as e:
                return f"Failed to set brightness: {e}"
        return "Brightness control not available"
    
    def increase_brightness(self, amount=10):
        """Increase brightness by amount"""
        new_brightness = min(100, self.current_brightness + amount)
        return self.set_brightness(new_brightness)
    
    def decrease_brightness(self, amount=10):
        """Decrease brightness by amount"""
        new_brightness = max(0, self.current_brightness - amount)
        return self.set_brightness(new_brightness)
    
    # Application Control
    def open_application(self, app_name):
        """Open an application by name"""
        try:
            # Common macOS applications
            app_map = {
                "chrome": "Google Chrome",
                "safari": "Safari",
                "firefox": "Firefox",
                "finder": "Finder",
                "terminal": "Terminal",
                "vscode": "Visual Studio Code",
                "code": "Visual Studio Code",
                "spotify": "Spotify",
                "slack": "Slack",
                "notes": "Notes",
                "calculator": "Calculator",
                "calendar": "Calendar",
                "mail": "Mail",
            }
            
            app_name_lower = app_name.lower()
            actual_name = app_map.get(app_name_lower, app_name)
            
            subprocess.run(['open', '-a', actual_name], check=True)
            return f"Opening {actual_name}"
        except Exception as e:
            return f"Failed to open {app_name}: {e}"
    
    def close_window(self):
        """Close current window"""
        try:
            pyautogui.hotkey('command', 'w')
            return "Closing current window"
        except Exception as e:
            return f"Failed to close window: {e}"
    
    def minimize_window(self):
        """Minimize current window"""
        try:
            pyautogui.hotkey('command', 'm')
            return "Minimizing window"
        except Exception as e:
            return f"Failed to minimize: {e}"
    
    # System Information
    def get_battery_status(self):
        """Get battery status"""
        try:
            battery = psutil.sensors_battery()
            if battery:
                percent = battery.percent
                plugged = "plugged in" if battery.power_plugged else "on battery"
                return f"Battery at {percent}%, {plugged}"
            return "Battery information not available"
        except:
            return "Cannot access battery information"
    
    def get_cpu_usage(self):
        """Get CPU usage"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            return f"CPU usage is at {cpu_percent}%"
        except:
            return "Cannot access CPU information"
    
    def get_memory_usage(self):
        """Get memory usage"""
        try:
            memory = psutil.virtual_memory()
            return f"Memory usage is at {memory.percent}%, {memory.available // (1024**3)} GB available"
        except:
            return "Cannot access memory information"
    
    def get_system_info(self):
        """Get comprehensive system info"""
        info = []
        info.append(self.get_battery_status())
        info.append(self.get_cpu_usage())
        info.append(self.get_memory_usage())
        return ". ".join(info)
    
    # Web Control
    def open_website(self, url):
        """Open a website"""
        try:
            if not url.startswith('http'):
                url = 'https://' + url
            webbrowser.open(url)
            return f"Opening {url}"
        except Exception as e:
            return f"Failed to open website: {e}"
    
    def google_search(self, query):
        """Perform Google search"""
        try:
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
            return f"Searching Google for {query}"
        except Exception as e:
            return f"Failed to search: {e}"
    
    def youtube_search(self, query):
        """Search YouTube"""
        try:
            url = f"https://www.youtube.com/results?search_query={query}"
            webbrowser.open(url)
            return f"Searching YouTube for {query}"
        except Exception as e:
            return f"Failed to search YouTube: {e}"
    
    # Screenshot
    def take_screenshot(self, filename="screenshot.png"):
        """Take a screenshot"""
        try:
            screenshot = pyautogui.screenshot()
            screenshot.save(filename)
            return filename
        except Exception as e:
            return None
    
    # File Operations
    def create_file(self, filename, content=""):
        """Create a new file"""
        try:
            with open(filename, 'w') as f:
                f.write(content)
            return f"Created file: {filename}"
        except Exception as e:
            return f"Failed to create file: {e}"
    
    def delete_file(self, filename):
        """Delete a file"""
        try:
            os.remove(filename)
            return f"Deleted file: {filename}"
        except Exception as e:
            return f"Failed to delete file: {e}"

if __name__ == "__main__":
    # Test system control
    sys_ctrl = SystemControl()
    
    print("Testing system info...")
    print(sys_ctrl.get_system_info())
    
    print("\nTesting volume control...")
    print(sys_ctrl.get_volume())
