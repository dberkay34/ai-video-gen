from __future__ import annotations

from typing import Optional
from uuid import UUID

from app.models import Job, JobCreate


class InMemoryJobStore:
    def __init__(self) -> None:
        self._jobs: dict[UUID, Job] = {}

    def create(self, request: JobCreate) -> Job:
        job = Job(request=request)
        self._jobs[job.id] = job
        return job

    def save(self, job: Job) -> None:
        self._jobs[job.id] = job

    def get(self, job_id: UUID) -> Optional[Job]:
        return self._jobs.get(job_id)


job_store = InMemoryJobStore()
