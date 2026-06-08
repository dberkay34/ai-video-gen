import subprocess
from pathlib import Path

from app.config import settings


def render_disclosure_stub(output_path: Path, title: str, disclosure_text: str) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    filter_text = (
        "color=c=black:s=1080x1920:d=3,"
        "drawtext=fontcolor=white:fontsize=64:x=(w-text_w)/2:y=(h-text_h)/2:"
        f"text='{_escape_drawtext(title)}',"
        "drawtext=fontcolor=yellow:fontsize=44:x=(w-text_w)/2:y=h-220:"
        f"text='{_escape_drawtext(disclosure_text)}'"
    )
    subprocess.run(
        [
            settings.ffmpeg_bin,
            "-y",
            "-f",
            "lavfi",
            "-i",
            filter_text,
            "-pix_fmt",
            "yuv420p",
            str(output_path),
        ],
        check=True,
    )


def _escape_drawtext(value: str) -> str:
    return value.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")

