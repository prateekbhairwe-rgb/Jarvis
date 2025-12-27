# JARVIS - Epic AI Assistant 🤖

An advanced AI-powered voice assistant for macOS with computer vision, natural language processing, and comprehensive system controls.

## Installation

```bash
cd "/Users/satyamrana/Desktop/Ai Projects/Jarvis"
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

---

## 📝 Complete Command List

### 🎥 Vision Commands

| Command                 | Action                                                        |
| ----------------------- | ------------------------------------------------------------- |
| **"What is this?"**     | Opens camera, captures frame, and uses AI to identify objects |
| **"Who is this?"**      | Detects and counts faces in camera view                       |
| **"Start vision mode"** | Continuous face detection for 10 seconds                      |

### 🔊 Volume Control

| Command                      | Action                                |
| ---------------------------- | ------------------------------------- |
| **"Increase volume"**        | Raises volume by 10%                  |
| **"Decrease volume"**        | Lowers volume by 10%                  |
| **"Set volume to [number]"** | Sets volume to specific level (0-100) |
| **"Mute"**                   | Sets volume to 0                      |

### ☀️ Brightness Control

| Command                          | Action                                    |
| -------------------------------- | ----------------------------------------- |
| **"Increase brightness"**        | Raises brightness by 10%                  |
| **"Decrease brightness"**        | Lowers brightness by 10%                  |
| **"Dim screen"**                 | Decreases brightness                      |
| **"Set brightness to [number]"** | Sets brightness to specific level (0-100) |

### 💻 Application Control

| Command               | Action                         |
| --------------------- | ------------------------------ |
| **"Open Chrome"**     | Launches Google Chrome         |
| **"Open Safari"**     | Launches Safari                |
| **"Open VS Code"**    | Launches Visual Studio Code    |
| **"Open Terminal"**   | Launches Terminal              |
| **"Open [app name]"** | Launches specified application |

### 📊 System Information

| Command              | Action                                    |
| -------------------- | ----------------------------------------- |
| **"Battery status"** | Reports battery level and charging status |
| **"System info"**    | Shows battery, CPU, and memory usage      |
| **"CPU usage"**      | Reports current CPU usage                 |
| **"Memory usage"**   | Reports RAM usage and availability        |

### 🌐 Web & Search

| Command                      | Action                             |
| ---------------------------- | ---------------------------------- |
| **"Google search [query]"**  | Opens Google with search query     |
| **"Search YouTube [query]"** | Searches YouTube for query         |
| **"Play music"**             | Plays random mood music on YouTube |
| **"Open Google"**            | Opens google.com                   |

### 🤖 AI Queries (Uses Gemini API)

| Command                     | Action                      |
| --------------------------- | --------------------------- |
| **"Ask Google [question]"** | Sends question to Gemini AI |
| **"Ask AI [question]"**     | Sends question to Gemini AI |
| **"Ask Gemini [question]"** | Sends question to Gemini AI |

> **Note**: AI queries will only work if you have API quota available. All other commands work offline!

### 🚪 Exit Commands

| Command        | Action        |
| -------------- | ------------- |
| **"Shutdown"** | Closes JARVIS |
| **"Exit"**     | Closes JARVIS |
| **"Quit"**     | Closes JARVIS |

---

## Features

- 🎤 **Voice Control** - Natural speech recognition
- 👁️ **Computer Vision** - Face detection and scene analysis
- 🤖 **AI Integration** - Gemini 2.0 Flash (only when requested)
- 💻 **System Controls** - Volume, brightness, apps
- 🌐 **Web Integration** - Search and browse
- 🧠 **Context Memory** - Remembers conversation

## Tips

- Speak clearly after "🎤 Listening..." appears
- Camera commands briefly activate webcam
- Say numbers clearly for volume/brightness (e.g., "Set volume to fifty")
- Use "Ask Google" prefix only when you need AI assistance
- Most commands work without internet!

## Troubleshooting

- **No audio**: Check microphone permissions
- **Camera not working**: Grant camera access to Terminal/Python
- **AI quota exceeded**: Wait or use non-AI commands
- **PyAudio errors**: Already installed, restart if needed

---

**Enjoy your JARVIS assistant!** 🚀
