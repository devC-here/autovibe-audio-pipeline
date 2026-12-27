# AGENTS.md — `autovibe-audio-pipeline`

Guidelines for AI coding agents working in the **AutoVibe Audio DSP Pipeline** repository (`autovibe-audio-pipeline`).

## Project Scope

Feature-driven Python audio processing CLI that extracts Librosa acoustic features and routes tracks through Spotify Pedalboard DSP chains (`LOFI`, `SLOWED_REVERB`, `BASS_BOOST`). See [ABOUT.md](ABOUT.md) for the module inventory and [README.md](README.md) for examples.

## Repository Layout

- `cli.py` — Command-line entrypoint (`-i`/`--input`, `-b`/`--batch`, `-o`/`--output`, `-v`/`--vibe`, `--analyze-only`, `--report`).
- `autovibe/__init__.py` — Package exports.
- `autovibe/analyzer.py` — Acoustic feature extraction (`AudioStats`, `AudioAnalyzer`).
- `autovibe/dsp.py` — Pedalboard DSP effect chains (`LOFI`, `SLOWED_REVERB`, `BASS_BOOST`).
- `autovibe/pipeline.py` — Vibe selection and track rendering (`AutoVibePipeline`).
- `tools/sheet_transcriber.py` — Auxiliary violin sheet-music transcription helper.
- `input/`, `output/` — Empty `.gitkeep` runtime staging folders.
- `requirements.txt` — Core runtime dependencies.

## Rules & Guardrails

1. **No binary media commits:** Never commit large input/output audio files (`.wav`, `.mp3`, `.flac`, `.ogg`) or generated `stats_report.json` reports into git; keep `input/` and `output/` holding only `.gitkeep`.
2. **Secret hygiene:** Never commit `.env` files, API tokens, or machine-specific paths.
3. **Preserve CLI flags & vibe names:** Keep existing CLI options (`-i`, `-b`, `-o`, `-v`, `--analyze-only`, `--report`) and vibe identifiers (`LOFI`, `SLOWED_REVERB`, `BASS_BOOST`) backward compatible.
4. **Lightweight validation:** Do not run massive batch audio conversions unprompted; validate changes with `--analyze-only` or a single small test sample.
5. **Clean tree:** Exclude `__pycache__/`, `.pytest_cache/`, and temporary audio artifacts from commits.

## Verification Commands

```bash
python cli.py --help
python -m py_compile cli.py autovibe/__init__.py autovibe/analyzer.py autovibe/dsp.py autovibe/pipeline.py tools/sheet_transcriber.py
```

For batch runs, point `-o` to a git-ignored directory and clean temporary artifacts before committing.
