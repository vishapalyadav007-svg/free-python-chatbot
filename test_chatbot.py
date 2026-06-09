import unittest

from chatbot import calculate, get_response


class ChatbotTests(unittest.TestCase):
    def test_calculation(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)

    def test_name_memory(self):
        response, name = get_response("mera naam Vishal hai")
        self.assertEqual(name, "Vishal")
        self.assertIn("Vishal", response)

        response, _ = get_response("mera naam kya hai", name)
        self.assertIn("Vishal", response)

    def test_help(self):
        response, _ = get_response("help")
        self.assertIn("maths", response)

    def test_unknown_message(self):
        response, _ = get_response("xyz abc")
        self.assertIn("samajh nahi paaya", response)


if __name__ == "__main__":
    unittest.main()
