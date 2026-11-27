"""Safety tests for the read-only CLI bridge discovery pilot."""
from pathlib import Path
import importlib.util
import types
import unittest
from unittest.mock import patch, Mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "cli_bridge_discovery", ROOT / "scripts/cli_bridge_discovery.py"
)
DISCOVERY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DISCOVERY)


class FakePipe:
    def fileno(self):
        return 123

    def close(self):
        pass


class FakeSelector:
    def __init__(self):
        self.active = False
        self.fileobj = None

    def register(self, fileobj, _events):
        self.fileobj = fileobj
        self.active = True

    def get_map(self):
        return {1: self.fileobj} if self.active else {}

    def select(self, _timeout):
        return [(types.SimpleNamespace(fd=123, fileobj=self.fileobj), None)]

    def unregister(self, _fileobj):
        self.active = False

    def close(self):
        pass


class CliBridgeDiscoveryTests(unittest.TestCase):
    def test_tool_registry_is_static_and_has_no_shell_entry(self):
        self.assertIn("git", DISCOVERY.ALLOWED_CLI_TOOLS)
        self.assertIn("cli-hub", DISCOVERY.ALLOWED_CLI_TOOLS)
        self.assertNotIn("sh", DISCOVERY.ALLOWED_CLI_TOOLS)
        self.assertNotIn("bash", DISCOVERY.ALLOWED_CLI_TOOLS)

    @patch.object(DISCOVERY, "probe", return_value={"exit_code": 0, "output": "ok", "timed_out": False})
    @patch.object(DISCOVERY.shutil, "which")
    def test_discovery_only_probes_present_allowlisted_tools(self, which, probe):
        which.side_effect = lambda name: "/usr/bin/git" if name == "git" else None
        result = DISCOVERY.discover()
        self.assertEqual(result["mode"], "read_only")
        self.assertFalse(result["policy"]["installations"])
        self.assertFalse(result["policy"]["writes"])
        self.assertEqual(result["summary"]["available"], 1)
        self.assertEqual(probe.call_count, 2)

    @patch.object(DISCOVERY.os, "read", side_effect=[b"version", b""])
    @patch.object(DISCOVERY.selectors, "DefaultSelector", FakeSelector)
    @patch.object(DISCOVERY.subprocess, "Popen")
    def test_probe_uses_argument_array_without_shell(self, popen, _selector, _read):
        process = Mock()
        process.stdout = FakePipe()
        process.poll.return_value = 0
        process.wait.return_value = 0
        popen.return_value = process
        result = DISCOVERY.probe("/usr/bin/git", ["--version"])
        args, kwargs = popen.call_args
        self.assertEqual(args[0], ["/usr/bin/git", "--version"])
        self.assertIs(kwargs["shell"], False)
        self.assertEqual(result["exit_code"], 0)
        self.assertEqual(result["output"], "version")

    def test_secret_redaction(self):
        text = "api_key=supersecret ghp_abcdefghijklmnopqrstuvwxyz123456"
        cleaned = DISCOVERY.redact(text)
        self.assertNotIn("supersecret", cleaned)
        self.assertNotIn("ghp_abcdefghijklmnopqrstuvwxyz123456", cleaned)


if __name__ == "__main__":
    unittest.main()
