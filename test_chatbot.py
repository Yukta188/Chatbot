import unittest
from chatbot import clean, get_response


class ChatbotTests(unittest.TestCase):
    def setUp(self):
        self.case = {"culprit": "kabir", "clues": [], "solved": False}

    def reply(self, text):
        return get_response(clean(text), "Asha", self.case)

    def test_letter_case(self):
        self.assertEqual(self.reply("HELLO!"), self.reply("hello"))

    def test_blank(self):
        self.assertIn("didn't type", self.reply("   "))

    def test_unsupported(self):
        self.assertIn("not in my case files", self.reply("what is the moon"))

    def test_needs_clues(self):
        self.assertIn("at least 2", self.reply("accuse kabir"))

    def test_solve(self):
        self.reply("search desk")
        self.reply("search door")
        self.assertIn("Case solved", self.reply("accuse Kabir"))


if __name__ == "__main__":
    unittest.main()
