from pathlib import Path

from app.config import settings
from app.utils.process import run_command


def musetalk_lip_sync(config_path: Path, result_dir: Path) -> None:
    if not settings.musetalk_dir:
        raise RuntimeError("MUSETALK_DIR is not configured.")

    run_command(
        [
            "python",
            "-m",
            "scripts.inference",
            "--inference_config",
            str(config_path),
            "--result_dir",
            str(result_dir),
        ],
        cwd=settings.musetalk_dir,
    )

