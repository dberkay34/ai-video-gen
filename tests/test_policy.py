import pytest

from app.models import JobCreate
from app.policy import PolicyError, validate_job_request


def test_policy_accepts_clear_disclosure() -> None:
    request = JobCreate(
        title="Test",
        script="Merhaba",
        confirmed_rights=True,
        disclosure_text="AI PARODI - GERCEK DEGILDIR",
    )

    validate_job_request(request)


def test_policy_requires_clear_disclosure() -> None:
    request = JobCreate(title="Test", script="Merhaba", confirmed_rights=True, disclosure_text="Parodi")

    with pytest.raises(PolicyError):
        validate_job_request(request)


def test_policy_requires_rights_confirmation() -> None:
    request = JobCreate(title="Test", script="Merhaba", disclosure_text="AI PARODI - GERCEK DEGILDIR")

    with pytest.raises(PolicyError):
        validate_job_request(request)
