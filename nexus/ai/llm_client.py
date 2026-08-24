import requests
import json

class LLMClient:
    def __init__(self, provider="ollama", base_url="http://localhost:11434", model="llama3:latest"):
        self.provider = provider
        self.base_url = base_url
        self.model = model

    def generate_response(self, prompt: str, system_prompt: str = "You are NEXUS, a helpful local AI assistant created by Ved Patel.") -> str:
        if self.provider == "ollama":
            try:
                payload = {
                    "model": self.model,
                    "prompt": prompt,
                    "system": system_prompt,
                    "stream": False
                }
                res = requests.post(f"{self.base_url}/api/generate", json=payload, timeout=8)
                if res.status_code == 200:
                    return res.json().get("response", "").strip()
            except Exception:
                pass  # Fall back to local embedded reasoning
        
        # Embedded offline fallback responses
        lower = prompt.lower()
        if "who are you" in lower or "what is your name" in lower:
            return "I am NEXUS, a privacy-first local AI assistant designed and engineered by Ved Patel."
        elif "who made you" in lower or "who created you" in lower:
            return "I was created by Ved Patel, a Computer Engineering student and developer based in Gujarat, India."
        elif "help" in lower or "what can you do" in lower:
            return ("I can assist you with system telemetry, take notes, perform calculations, "
                    "answer technical questions, and automate local desktop tasks.")
        else:
            return f"NEXUS [Offline Mode]: I received your query: '{prompt}'. Connect an active local Ollama instance (llama3/mistral) for full generative responses."
