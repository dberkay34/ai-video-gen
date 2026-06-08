from __future__ import annotations

from enum import Enum
from pathlib import Path
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class JobStatus(str, Enum):
    queued = "queued"
    running = "running"
    completed = "completed"
    failed = "failed"


class CharacterMode(str, Enum):
    synthetic = "synthetic"
    consented_actor = "consented_actor"


class PipelineMode(str, Enum):
    face_only = "face_only"
    full = "full"


class JobCreate(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    script: str = Field(min_length=1, max_length=1200)
    pipeline_mode: PipelineMode = PipelineMode.face_only
    character_mode: CharacterMode = CharacterMode.synthetic
    confirmed_rights: bool = False
    source_video_path: Optional[Path] = None
    character_image_path: Optional[Path] = None
    audio_path: Optional[Path] = None
    output_name: str = Field(default="face_only.mp4", min_length=1, max_length=160)
    disclosure_text: str = "AI PARODI - GERCEK DEGILDIR"


class Job(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    status: JobStatus = JobStatus.queued
    request: JobCreate
    output_path: Optional[Path] = None
    error: Optional[str] = None
