import unittest
from nexus.core.engine import NexusEngine
from nexus.tools.system_tools import SystemTools

class TestNexusEngine(unittest.TestCase):
    def setUp(self):
        self.engine = NexusEngine({"assistant": {"user_name": "Ved"}})

    def test_calculation(self):
        res = self.engine.process_command("calc (25 * 4) + 50")
        self.assertIn("150", res)

    def test_system_info(self):
        info = SystemTools.get_system_info()
        self.assertIn("os", info)
        self.assertIn("time", info)

    def test_notes(self):
        save_res = self.engine.process_command("note Complete Semester 5 project submission")
        self.assertIn("saved", save_res.lower())
        list_res = self.engine.process_command("notes")
        self.assertIn("Semester 5", list_res)

    def test_identity(self):
        res = self.engine.process_command("Who created you?")
        self.assertIn("Ved Patel", res)

if __name__ == '__main__':
    unittest.main()
