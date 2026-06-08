from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Mapping, Optional


def run_command(
    command: list[str],
    cwd: Optional[Path] = None,
    input_text: Optional[str] = None,
    env: Optional[Mapping[str, str]] = None,
) -> None:
    result = subprocess.run(
        command,
        cwd=cwd,
        input=input_text,
        env=env,
        text=True,
        capture_output=True,
    )
    if result.returncode != 0:
        details = "\n".join(
            part
            for part in [
                f"Command failed with exit code {result.returncode}: {' '.join(command)}",
                result.stdout.strip(),
                result.stderr.strip(),
            ]
            if part
        )
        raise RuntimeError(details)
