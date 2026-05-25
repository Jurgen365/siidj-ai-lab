import unittest

from siid_loader import is_valid_siid_code, load_valid_siid_code


class TestSiidLoader(unittest.TestCase):
    def test_loads_siid_code_from_siid_fenced_block(self):
        ai_output = """Texto de apoyo\n```siid\nSIID_CREATE USER_123\nSIID_ASSIGN ROLE_ADMIN\n```"""

        loaded = load_valid_siid_code(ai_output)

        self.assertEqual(loaded, "SIID_CREATE USER_123\nSIID_ASSIGN ROLE_ADMIN")

    def test_loads_siid_code_from_generic_fenced_block(self):
        ai_output = """```txt\nSIID_CREATE USER_999\n```"""

        loaded = load_valid_siid_code(ai_output)

        self.assertEqual(loaded, "SIID_CREATE USER_999")

    def test_rejects_non_siid_content(self):
        with self.assertRaises(ValueError):
            load_valid_siid_code("Este texto solo explica una idea, pero no contiene instrucciones SIID.")

    def test_is_valid_siid_code_rejects_markdown_fences(self):
        self.assertFalse(is_valid_siid_code("```siid\\nSIID_X\\n```"))


if __name__ == "__main__":
    unittest.main()
