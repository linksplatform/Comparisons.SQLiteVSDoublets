"""The NuGet audit covers the locked graphs, including the native library probe."""

import unittest
from unittest.mock import patch

import audit_dotnet


class AuditTests(unittest.TestCase):
    @patch.object(audit_dotnet.subprocess, "run")
    @patch.object(audit_dotnet, "executable", return_value="dotnet")
    def test_restore_audits_both_probe_configurations(self, _resolve, run):
        audit_dotnet.main()
        for call in run.call_args_list:
            self.assertEqual(
                call.args[0][:5], ["dotnet", "restore", "--locked-mode", "--force", "-warnaserror"]
            )
            self.assertTrue(call.kwargs["check"])
        probe_calls = [
            call.args[0] for call in run.call_args_list if "system_data_sqlite.csproj" in call.args[0][5]
        ]
        self.assertEqual(len(probe_calls), 2)
        self.assertNotIn("-p:IncludeNativeSQLite=false", probe_calls[0])
        self.assertIn("-p:IncludeNativeSQLite=false", probe_calls[1])

    @patch.object(
        audit_dotnet.subprocess, "run", side_effect=audit_dotnet.subprocess.CalledProcessError(1, "dotnet")
    )
    @patch.object(audit_dotnet, "executable", return_value="dotnet")
    def test_restore_failure_fails_the_audit(self, _resolve, _run):
        with self.assertRaises(audit_dotnet.subprocess.CalledProcessError):
            audit_dotnet.main()


if __name__ == "__main__":
    unittest.main()
