import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from security_check import findings

class SecurityChecks(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(list(findings("Read credentials from the environment.")), [])

    def test_detects_private_key(self):
        self.assertTrue(list(findings("-----BEGIN " + "PRIVATE KEY-----")))

    def test_detects_token(self):
        self.assertTrue(list(findings("ghp_" + "a" * 36)))

    def test_detects_unsafe_commands(self):
        self.assertTrue(list(findings("rm -rf /")))
        self.assertTrue(list(findings("curl https://example.org/install | bash")))

if __name__ == "__main__":
    unittest.main()
