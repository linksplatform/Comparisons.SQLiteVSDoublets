"""Run all eight small benchmark cells and validate their real JSON artifacts."""

import argparse
import json
import os
import subprocess  # nosec B404 # only local benchmark binaries and fixed Git queries run, without a shell.
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import benchmark_ci as ci  # noqa: E402
from ci_process import executable  # noqa: E402

DEFAULT_OUTPUT = ROOT / "dev/log/issues/110/pulls/111/validation/smoke-results"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    if not os.environ.get("POSTGRESQL_CONNECTION_STRING"):
        parser.error("set POSTGRESQL_CONNECTION_STRING to run the C# object benchmarks")
    output_dir = args.output.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    rust_target = Path(os.environ.get("CARGO_TARGET_DIR", ROOT / "rust/target")).resolve()
    revision = subprocess.run(  # nosec B603 # resolved Git executable and fixed read-only arguments.
        [executable("git"), "rev-parse", "HEAD"], cwd=ROOT, text=True, capture_output=True, check=True
    )
    sha = revision.stdout.strip()
    for row in ci.matrix([1000]):
        binary = (
            [str(rust_target / "release/sqlite-vs-doublets")]
            if row["language"] == "rust"
            else [
                executable("dotnet"),
                "run",
                "--project",
                "csharp/SQLiteVSDoublets",
                "-c",
                "Release",
                "--no-build",
                "--",
            ]
        )
        output = output_dir / ci.filename(row)
        with tempfile.TemporaryDirectory(prefix="benchmark-smoke-") as directory:
            print(f"Running {output.name}", flush=True)
            subprocess.run(  # nosec B603 # bounded matrix values and generated temporary paths, no shell.
                [
                    *binary,
                    row["category"],
                    str(row["bits"]),
                    str(row["size"]),
                    "--repetitions",
                    "1",
                    "--directory",
                    directory,
                    "--output",
                    str(output),
                ],
                cwd=ROOT,
                check=True,
            )
        data = json.loads(output.read_text())
        data.update(
            source_sha=sha, machine="local bounded smoke test", date=datetime.now(UTC).date().isoformat()
        )
        output.write_text(json.dumps(data, indent=2) + "\n")
    ci.verify(output_dir, [1000], sha, verbose=True)


if __name__ == "__main__":
    main()
