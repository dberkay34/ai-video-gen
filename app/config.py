from __future__ import annotations

from pathlib import Path
from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    app_env: str = "local"
    data_dir: Path = Path("./input")
    output_dir: Path = Path("./output")

    ffmpeg_bin: str = "ffmpeg"
    ffprobe_bin: str = "ffprobe"

    facefusion_dir: Optional[Path] = Path("./tools/facefusion")
    musetalk_dir: Optional[Path] = None
    wav2lip_dir: Optional[Path] = None
    piper_bin: Optional[str] = None

    enable_face_swap: bool = True
    enable_lip_sync: bool = True
    enable_tts: bool = True


settings = Settings()
