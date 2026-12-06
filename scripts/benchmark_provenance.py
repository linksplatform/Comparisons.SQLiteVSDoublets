"""Record the library and toolchain versions used by a benchmark job."""

import argparse
import json
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def library_versions(language, root=ROOT):
    """Read the resolved Doublets version from the benchmark project's lockfile."""
    if language == "Rust":
        lock = tomllib.loads((root / "rust/Cargo.lock").read_text(encoding="utf-8"))
        versions = {entry["version"] for entry in lock["package"] if entry["name"] == "doublets"}
        if len(versions) != 1:
            raise ValueError("Cargo.lock must resolve exactly one doublets version")
        return {"doublets": versions.pop()}
    if language != "C#":
        raise ValueError(f"Unknown benchmark language: {language}")
    lock = json.loads((root / "csharp/SQLiteVSDoublets/packages.lock.json").read_text(encoding="utf-8"))
    package = "Platform.Data.Doublets"
    versions = {
        dependencies[package]["resolved"]
        for dependencies in lock["dependencies"].values()
        if package in dependencies
    }
    if len(versions) != 1:
        raise ValueError("packages.lock.json must resolve exactly one Platform.Data.Doublets version")
    return {package: versions.pop()}


def record(path, toolchain, root=ROOT):
    """Add a software snapshot while preserving every measurement and existing metadata field."""
    if not toolchain.strip():
        raise ValueError("Missing measured toolchain version")
    data = json.loads(path.read_text(encoding="utf-8"))
    data["software"] = {"libraries": library_versions(data["language"], root), "toolchain": toolchain}
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--toolchain", required=True, help="rustc --version or the measured .NET SDK version")
    args = parser.parse_args()
    record(args.report, args.toolchain)


if __name__ == "__main__":
    main()
