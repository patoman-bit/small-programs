import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from file_hash_checker import sha256_of
from log_analyzer import analyze
from password_strength import score_password


class TestTools(unittest.TestCase):
    def test_weak_password(self):
        self.assertEqual(score_password("password")["label"], "weak")

    def test_strong_password(self):
        self.assertGreaterEqual(score_password("Correct-Horse-Battery-Staple-42!")["score"], 3)

    def test_log_analyzer_flags_repeat_ip(self):
        text = "\n".join(["Failed password from 203.0.113.10"] * 3)
        self.assertEqual(analyze(text)["203.0.113.10"], 3)

    def test_hash_of_known_content(self):
        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(b"hello")
            name = f.name
        # SHA-256("hello")
        self.assertEqual(
            sha256_of(Path(name)),
            "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824",
        )


if __name__ == "__main__":
    unittest.main()
