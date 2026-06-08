from app.models import CharacterMode, JobCreate


class PolicyError(ValueError):
    pass


def validate_job_request(request: JobCreate) -> None:
    if request.character_mode not in {CharacterMode.synthetic, CharacterMode.consented_actor}:
        raise PolicyError("Only synthetic or consented actor characters are supported.")

    if not request.confirmed_rights:
        raise PolicyError("You must confirm the character is synthetic, yours, or used with consent.")

    disclosure = request.disclosure_text.strip().lower()
    required_terms = ("ai", "gercek degildir")
    if not all(term in disclosure for term in required_terms):
        raise PolicyError("Disclosure text must clearly say the video is AI generated and not real.")
