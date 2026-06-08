# AI Video Gen

Self-hosted video pipeline scaffold for consent-based or synthetic parody content.

## Scope

This project is structured for:

- Synthetic or consent-based character generation
- Text-to-speech using allowed voices
- Lip sync for generated/authorized characters
- FFmpeg-based vertical reel export
- Visible parody/disclosure watermarking

It is not intended for impersonating real people, public figures, or political figures without consent.

## Quick Start

```bash
cp .env.example .env
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Pipeline

```text
POST /jobs
  -> validate consent/synthetic-only policy
  -> prepare media with FFmpeg
  -> face swap authorized/synthetic character
  -> render vertical reel with disclosure
  -> return output path
```

## External Tools

The wrappers in `app/adapters/` are intentionally thin. Point each env var to the local checkout or executable you install:

- `FFMPEG_BIN`
- `FACEFUSION_DIR`
- `MUSETALK_DIR`
- `WAV2LIP_DIR`
- `PIPER_BIN`

## Face-Only Run

Use this only with your own face, a consented actor, or a synthetic/parody character.

```bash
python scripts/run_face_only.py \
  --video input/tofita_berensaat.mp4 \
  --face input/face.jpg \
  --confirmed-rights
```

Defaults:

```text
input/tofita_berensaat.mp4
output/face_only.mp4
```
# ai-video-gen
