<div align="center">

# ⚡ NEXUS — Privacy-First Local AI Voice & Task Assistant

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Ollama](https://img.shields.io/badge/Ollama-Local_LLMs-black?style=for-the-badge&logo=ollama&logoColor=white)](https://ollama.com/)
[![Whisper](https://img.shields.io/badge/OpenAI-Whisper_STT-blue?style=for-the-badge&logo=openai&logoColor=white)](https://github.com/openai/whisper)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

An intelligent, zero-cloud-dependency AI desktop assistant designed to run large language models, speech recognition, and system automation entirely on local hardware.

[Architecture](#-architecture) • [Features](#-features) • [Installation](#-installation) • [Commands](#-command-reference) • [Configuration](#-configuration)

</div>

---

## 🏗️ Architecture

```mermaid
flowchart TD
    User([User Voice / Text Input]) --> Router{NEXUS Engine Router}
    
    Router -->|Local System Command| Tools[System Tools Engine]
    Router -->|Knowledge / Chat Query| LLM[Local Ollama / Llama-3 Engine]
    
    Tools --> SystemInfo[OS Specs & Telemetry]
    Tools --> Notes[Local JSON Notes Store]
    Tools --> Calculator[Safe Math Evaluator]
    
    LLM --> Synth[Piper TTS / Audio Synthesis]
    Tools --> Synth
    Synth --> Output([Response / Voice Output])
```

---

## ✨ Key Features

- **🔒 100% Local & Private:** Runs entirely offline using local LLMs (Ollama Llama 3 / Mistral) without sending telemetry or private data to external cloud APIs.
- **🎙️ Modular Speech Architecture:** Supports Whisper for high-accuracy speech-to-text and Piper / pyttsx3 for low-latency text-to-speech.
- **⚙️ Desktop Automation:** Includes note-taking, memory persistence, arithmetic evaluation, and hardware telemetry monitoring.
- **🔌 Extensible Tool Plugin System:** Clean Python OOP abstraction allowing rapid addition of custom skills and IoT triggers (e.g. Arduino/ESP32 home sensors).

---

## 🚀 Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/patel1234-bit/nexus-ai-assistant.git
cd nexus-ai-assistant
```

### 2. Set up virtual environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
```

### 3. (Optional) Run with Local Ollama
To enable local LLM inference:
```bash
ollama run llama3
```

### 4. Start NEXUS
```bash
python main.py
```

---

## 💬 Command Reference

| Command | Example | Description |
| :--- | :--- | :--- |
| `calc <expression>` | `calc (128 * 4) + 50` | Evaluates arithmetic expressions safely |
| `note <text>` | `note Prepare IoT presentation for Friday` | Appends a note with timestamp to local storage |
| `notes` | `notes` | Displays all recorded notes |
| `sysinfo` | `sysinfo` | Reports OS, architecture, and system time |
| `*Free text query*` | `Explain how an ESP32 sensor works` | Routes to local LLM for full generative answer |

---

## 🧪 Running Tests
```bash
python -m unittest discover tests
```

---

## 👨‍💻 Author
**Ved Patel**  
Diploma in Computer Engineering (Semester 5) • R.C. Technical Institute  
GitHub: [@patel1234-bit](https://github.com/patel1234-bit)

---

## 📜 License
Distributed under the MIT License. See [LICENSE](LICENSE) for details.
