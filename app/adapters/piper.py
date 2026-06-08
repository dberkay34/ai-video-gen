from pathlib import Path

from app.config import settings
from app.utils.process import run_command


def synthesize_with_piper(text: str, model_path: Path, output_wav: Path) -> None:
    if not settings.piper_bin:
        raise RuntimeError("PIPER_BIN is not configured.")

    run_command(
        [
            settings.piper_bin,
            "--model",
            str(model_path),
            "--output_file",
            str(output_wav),
        ],
        input_text=text,
    )

