from pathlib import Path
import os

from app.config import settings
from app.utils.process import run_command


def facefusion_headless(source_path: Path, target_path: Path, output_path: Path) -> None:
    if not settings.facefusion_dir:
        raise RuntimeError("FACEFUSION_DIR is not configured.")

    facefusion_dir = settings.facefusion_dir.resolve()
    facefusion_python = facefusion_dir / ".venv" / "bin" / "python"
    if not facefusion_python.exists():
        raise RuntimeError(f"FaceFusion Python not found: {facefusion_python}")

    run_command(
        [
            str(facefusion_python),
            "facefusion.py",
            "headless-run",
            "-s",
            str(source_path.resolve()),
            "-t",
            str(target_path.resolve()),
            "-o",
            str(output_path.resolve()),
            "--processors",
            "face_swapper",
            "--face-selector-mode",
            "one",
            "--face-detector-score",
            "0.3",
            "--face-landmarker-score",
            "0.3",
            "--face-swapper-model",
            "inswapper_128",
            "--face-swapper-weight",
            "1.0",
            "--execution-providers",
            "coreml",
            "cpu",
            "--output-video-quality",
            "90",
        ],
        cwd=facefusion_dir,
        env={**os.environ, "PATH": f"{facefusion_python.parent}:{os.environ.get('PATH', '')}"},
    )
