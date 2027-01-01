import tempfile
import unittest
from pathlib import Path

from craftcheck.audit import audit_server


class AuditTests(unittest.TestCase):
    def make_server(self, content="online-mode=true\nserver-port=25565\n"):
        temp = tempfile.TemporaryDirectory()
        root = Path(temp.name)
        (root / "server.properties").write_text(content, encoding="utf-8")
        return temp, root

    def test_duplicate_key(self):
        temp, root = self.make_server("online-mode=true\nonline-mode=false\n")
        self.addCleanup(temp.cleanup)
        self.assertIn("properties.duplicate", {f.code for f in audit_server(root)})

    def test_invalid_port(self):
        temp, root = self.make_server("server-port=70000\n")
        self.addCleanup(temp.cleanup)
        self.assertIn("server.invalid_port", {f.code for f in audit_server(root)})

    def test_offline_mode_warning(self):
        temp, root = self.make_server("online-mode=false\n")
        self.addCleanup(temp.cleanup)
        self.assertIn("server.offline_mode", {f.code for f in audit_server(root)})

    def test_does_not_modify_config(self):
        temp, root = self.make_server()
        self.addCleanup(temp.cleanup)
        before = (root / "server.properties").read_bytes()
        audit_server(root)
        self.assertEqual(before, (root / "server.properties").read_bytes())

    def test_missing_properties(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(audit_server(folder)[0].code, "properties.missing")

    def test_eula_comment_does_not_count(self):
        temp, root = self.make_server()
        self.addCleanup(temp.cleanup)
        (root / "eula.txt").write_text("# eula=true\neula=false\n")
        self.assertIn("eula.not_accepted", {f.code for f in audit_server(root)})

    def test_eula_key_prefix_does_not_count(self):
        temp, root = self.make_server()
        self.addCleanup(temp.cleanup)
        (root / "eula.txt").write_text("not-eula=true\n")
        self.assertIn("eula.not_accepted", {f.code for f in audit_server(root)})

    def test_active_eula_true_counts(self):
        temp, root = self.make_server()
        self.addCleanup(temp.cleanup)
        (root / "eula.txt").write_text("# old value\neula=true\n")
        self.assertNotIn("eula.not_accepted", {f.code for f in audit_server(root)})


if __name__ == "__main__":
    unittest.main()
