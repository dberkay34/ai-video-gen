from __future__ import annotations

import argparse
from pathlib import Path

from app.models import CharacterMode, Job, JobCreate, PipelineMode
from app.pipeline import run_pipeline
from app.policy import validate_job_request


ROOT = Path(__file__).resolve().parents[1]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the face-only video pipeline.")
    parser.add_argument("--video", type=Path, default=ROOT / "input" / "tofita_berensaat.mp4")
    parser.add_argument(
        "--face",
        type=Path,
        required=True,
        help="Path to a synthetic, owned, or explicitly consented face image.",
    )
    parser.add_argument("--output-name", default="face_only.mp4")
    parser.add_argument(
        "--confirmed-rights",
        action="store_true",
        help="Confirm the face is synthetic, yours, or used with explicit consent.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    request = JobCreate(
        title="Face-only render",
        script="Face-only pipeline; voice is skipped.",
        pipeline_mode=PipelineMode.face_only,
        character_mode=CharacterMode.synthetic,
        confirmed_rights=args.confirmed_rights,
        source_video_path=args.video,
        character_image_path=args.face,
        output_name=args.output_name,
        disclosure_text="AI PARODI - GERCEK DEGILDIR",
    )
    try:
        validate_job_request(request)
    except Exception as exc:
        raise SystemExit(str(exc)) from exc

    job = run_pipeline(Job(request=request))
    if job.error:
        raise SystemExit(job.error)
    print(job.output_path)


if __name__ == "__main__":
    main()
