"""Restore all .NET projects with NuGet auditing and warnings treated as errors."""

import subprocess  # nosec B404 # fixed tool and argument lists without a shell.
from pathlib import Path

from ci_process import executable


def main():
    root = Path(__file__).resolve().parents[1]
    projects = sorted(
        path
        for directory in ("csharp", "experiments")
        for path in (root / directory).rglob("*.csproj")
        if not any(part in ("bin", "obj") for part in path.relative_to(root).parts)
    )
    if not projects:
        raise SystemExit("No NuGet projects found")

    restore = [executable("dotnet"), "restore", "--locked-mode", "--force", "-warnaserror"]
    for project in projects:
        subprocess.run(  # nosec B603 # fixed options and discovered project paths, no shell.
            [*restore, str(project)], cwd=root, check=True
        )
    native_probe = root / "experiments/system_data_sqlite/system_data_sqlite.csproj"
    subprocess.run(  # nosec B603 # audit the alternate dependency graph, no shell.
        [*restore, str(native_probe), "-p:IncludeNativeSQLite=false"], cwd=root, check=True
    )


if __name__ == "__main__":
    main()
