class SpeechEngine:
    def __init__(self, enabled=False, stt_engine="whisper", tts_engine="piper"):
        self.enabled = enabled
        self.stt_engine = stt_engine
        self.tts_engine = tts_engine

    def speak(self, text: str):
        if not self.enabled:
            return
        try:
            # Pluggable TTS implementation wrapper
            print(f"🔊 [NEXUS Voice]: {text}")
        except Exception as e:
            print(f"TTS Error: {e}")

    def listen(self) -> str:
        if not self.enabled:
            return ""
        # Simulated or microphone capture
        return ""
