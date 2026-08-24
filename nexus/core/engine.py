import re
from nexus.ai.llm_client import LLMClient
from nexus.tools.system_tools import SystemTools
from nexus.audio.speech_engine import SpeechEngine

class NexusEngine:
    def __init__(self, config=None):
        self.config = config or {}
        llm_cfg = self.config.get('llm', {})
        self.llm = LLMClient(
            provider=llm_cfg.get('provider', 'ollama'),
            base_url=llm_cfg.get('base_url', 'http://localhost:11434'),
            model=llm_cfg.get('model', 'llama3:latest')
        )
        audio_cfg = self.config.get('audio', {})
        self.speech = SpeechEngine(
            enabled=audio_cfg.get('enabled', False),
            stt_engine=audio_cfg.get('stt_engine', 'whisper'),
            tts_engine=audio_cfg.get('tts_engine', 'piper')
        )
        self.user_name = self.config.get('assistant', {}).get('user_name', 'Ved')

    def process_command(self, query: str) -> str:
        query = query.strip()
        if not query:
            return "Please provide a query."

        lower = query.lower()

        # Command Dispatcher
        if lower.startswith("calc ") or lower.startswith("calculate "):
            expr = re.sub(r'^(calc|calculate)\s+', '', query, flags=re.IGNORECASE)
            return SystemTools.calculate(expr)
        
        elif lower.startswith("note ") or lower.startswith("remember "):
            note_text = re.sub(r'^(note|remember)\s+', '', query, flags=re.IGNORECASE)
            return SystemTools.add_note(note_text)
        
        elif lower in ["notes", "list notes", "show notes"]:
            return SystemTools.list_notes()
        
        elif lower in ["system", "sysinfo", "specs", "system info"]:
            info = SystemTools.get_system_info()
            return (f"🖥️ System Specs:\n"
                    f"• OS: {info['os']} {info['os_release']} ({info['architecture']})\n"
                    f"• Processor: {info['processor']}\n"
                    f"• Local Time: {info['time']}")
        
        elif lower in ["time", "what time is it", "current time"]:
            return f"Current local time: {SystemTools.get_system_info()['time']}"

        # Otherwise route to LLM / Generative Engine
        response = self.llm.generate_response(query)
        self.speech.speak(response)
        return response
