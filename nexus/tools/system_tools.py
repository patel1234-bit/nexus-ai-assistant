import os
import platform
import json
import datetime

NOTES_FILE = os.path.join(os.path.dirname(__file__), '..', '..', 'notes.json')

class SystemTools:
    @staticmethod
    def get_system_info():
        return {
            "os": platform.system(),
            "os_release": platform.release(),
            "architecture": platform.machine(),
            "processor": platform.processor(),
            "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    @staticmethod
    def calculate(expression: str):
        try:
            # Safe basic arithmetic evaluator
            allowed_chars = set("0123456789+-*/(). %")
            if not set(expression).issubset(allowed_chars):
                return "Error: Expression contains forbidden characters."
            result = eval(expression, {"__builtins__": None}, {})
            return f"Result: {result}"
        except Exception as e:
            return f"Calculation error: {str(e)}"

    @staticmethod
    def add_note(text: str):
        notes = []
        if os.path.exists(NOTES_FILE):
            try:
                with open(NOTES_FILE, 'r') as f:
                    notes = json.load(f)
            except Exception:
                notes = []
        
        entry = {
            "id": len(notes) + 1,
            "text": text,
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        notes.append(entry)
        with open(NOTES_FILE, 'w') as f:
            json.dump(notes, f, indent=2)
        return f"Note #{entry['id']} saved: '{text}'"

    @staticmethod
    def list_notes():
        if not os.path.exists(NOTES_FILE):
            return "No notes recorded yet."
        try:
            with open(NOTES_FILE, 'r') as f:
                notes = json.load(f)
            if not notes:
                return "Your notebook is empty."
            res = ["Your Saved Notes:"]
            for n in notes:
                res.append(f"[{n['id']}] {n['timestamp']} - {n['text']}")
            return "\n".join(res)
        except Exception as e:
            return f"Error reading notes: {e}"
