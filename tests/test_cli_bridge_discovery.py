"""Safety tests for the read-only CLI bridge discovery pilot."""
from pathlib import Path
import importlib.util
import unittest
from unittest.mock import patch, Mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "cli_bridge_discovery", ROOT / "scripts/cli_bridge_discovery.py"
)
DISCOVERY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DISCOVERY)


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

    @patch.object(DISCOVERY.subprocess, "run")
    def test_probe_uses_argument_array_without_shell(self, run):
        run.return_value = Mock(returncode=0, stdout="version", stderr="")
        result = DISCOVERY.probe("/usr/bin/git", ["--version"])
        args, kwargs = run.call_args
        self.assertEqual(args[0], ["/usr/bin/git", "--version"])
        self.assertIs(kwargs["shell"], False)
        self.assertEqual(kwargs["timeout"], DISCOVERY.TIMEOUT_SECONDS)
        self.assertEqual(result["exit_code"], 0)

    def test_secret_redaction(self):
        text = "api_key=supersecret ghp_abcdefghijklmnopqrstuvwxyz123456"
        cleaned = DISCOVERY.redact(text)
        self.assertNotIn("supersecret", cleaned)
        self.assertNotIn("ghp_abcdefghijklmnopqrstuvwxyz123456", cleaned)


if __name__ == "__main__":
    unittest.main()
