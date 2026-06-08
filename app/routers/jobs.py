from uuid import UUID

from fastapi import APIRouter, HTTPException

from app.models import Job, JobCreate
from app.pipeline import run_pipeline
from app.policy import PolicyError
from app.store import job_store

router = APIRouter()


@router.post("", response_model=Job)
def create_job(request: JobCreate) -> Job:
    try:
        job = job_store.create(request)
        completed = run_pipeline(job)
        job_store.save(completed)
        return completed
    except PolicyError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/{job_id}", response_model=Job)
def get_job(job_id: UUID) -> Job:
    job = job_store.get(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

