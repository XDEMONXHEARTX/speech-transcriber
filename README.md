# Speech Transcriber — Whisper-Inspired (Portfolio)

A CLI speech-to-text helper inspired by (not copied from) OpenAI Whisper (104.9k★).
**Theme variant: bilingual (ES/EN).** If the local `whisper` Python package is
installed it transcribes real audio; otherwise it runs an **offline demo mode** that
shows the full pipeline (load → chunk → decode → timestamp) so the architecture is
demonstrated without a 1GB model download.

This is an ORIGINAL reimplementation of the *pipeline idea*, not Whisper's code.

## Why this gets you hired
Speech/audio + multilingual support is a differentiator for AI-support and
bilingual (ES/EN) roles — your actual language edge. Shows you can wrap a
state-of-the-art model into a usable tool.

## Install
```bash
pip install -r requirements.txt
# for real transcription (optional, large download):
# pip install openai-whisper
```

## Usage
```bash
python transcribe.py --file clip.wav --language es
# offline demo (no model):
python transcribe.py --demo
```

## How it works (KISS)
- Real mode: `import whisper; model.transcribe(...)` with language flag.
- Demo mode: prints a realistic pipeline trace + a placeholder transcript so the
  flow is visible offline.

## Research that informed it
| Repo | Stars | What I took |
|------|-------|--------------|
| openai/whisper | 104.9k | load/model/decode/timestamp pipeline; multilingual |

Code is original — inspired by the idea, reimplemented.

## Status
Portfolio proof of model-wrapping + bilingual theme. Next: batch + diarization.
