from pathlib import Path

from app.adapters.facefusion import facefusion_headless
from app.config import settings
from app.models import Job, JobStatus, PipelineMode
from app.services.ffmpeg import render_disclosure_stub


def run_pipeline(job: Job) -> Job:
    job.status = JobStatus.running
    try:
        output_dir = Path(settings.output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / job.request.output_name

        if job.request.pipeline_mode == PipelineMode.face_only:
            _run_face_only(job, output_path)
        else:
            # First milestone for future full mode: deterministic stub render.
            render_disclosure_stub(
                output_path=output_path,
                title=job.request.title,
                disclosure_text=job.request.disclosure_text,
            )

        job.output_path = output_path
        job.status = JobStatus.completed
        return job
    except Exception as exc:
        job.status = JobStatus.failed
        job.error = str(exc)
        return job


def _run_face_only(job: Job, output_path: Path) -> None:
    if not settings.enable_face_swap:
        raise RuntimeError("Face swap is disabled. Set ENABLE_FACE_SWAP=true.")
    if not job.request.source_video_path:
        raise RuntimeError("source_video_path is required for face-only pipeline.")
    if not job.request.character_image_path:
        raise RuntimeError("character_image_path is required for face-only pipeline.")
    if not job.request.source_video_path.exists():
        raise RuntimeError(f"Source video not found: {job.request.source_video_path}")
    if not job.request.character_image_path.exists():
        raise RuntimeError(f"Character image not found: {job.request.character_image_path}")

    facefusion_headless(
        source_path=job.request.character_image_path,
        target_path=job.request.source_video_path,
        output_path=output_path,
    )
