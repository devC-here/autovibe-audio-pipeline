# ABOUT — `autovibe-audio-pipeline`

> **Stack:** Python · Librosa · Spotify Pedalboard · SoundFile · NumPy · tqdm
> **Distribution:** Sanitized public repository (`@devC-here`)
> **Agent Guidelines:** [AGENTS.md](AGENTS.md) · **Usage:** [README.md](README.md)

## Overview

`autovibe-audio-pipeline` analyzes input audio tracks using Librosa acoustic metrics, automatically selects (or accepts an explicit) vibe preset, and renders processed output audio through Spotify Pedalboard DSP chains.

## Directory Structure

- `cli.py` — CLI driver supporting single-file, batch, analyze-only, and JSON report modes.
- `autovibe/` — Core analysis, DSP chain construction, and pipeline orchestration package.
- `tools/` — Auxiliary utilities (`sheet_transcriber.py`).
- `input/`, `output/` — Runtime staging directories tracked via `.gitkeep`.
- `requirements.txt` — `pedalboard>=0.8.0`, `librosa>=0.10.0`, `numpy>=1.23.0`, `soundfile>=0.12.0`, `tqdm>=4.65.0`.

## Module & Symbol Reference

| File | Description & Key Symbols |
| :--- | :--- |
| `cli.py` | `main()`, `SUPPORTED_EXTENSIONS`. Flags: `-i`/`--input`, `-b`/`--batch`, `-o`/`--output` (default `output`), `-v`/`--vibe` (`LOFI` / `SLOWED_REVERB` / `BASS_BOOST`), `--analyze-only`, `--report` (default `stats_report.json`). |
| `autovibe/__init__.py` | Package public exports. |
| `autovibe/analyzer.py` | `AudioStats` (`to_dict`), `AudioAnalyzer` (`analyze`) — Librosa acoustic feature extraction. |
| `autovibe/dsp.py` | `create_lofi_board()`, `create_slowed_reverb_board()`, `create_bass_boost_board()` — Pedalboard DSP chains. |
| `autovibe/pipeline.py` | `AutoVibePipeline` (`__init__`, `determine_vibe`, `process_track`) — Feature-to-vibe routing and processing. |
| `tools/sheet_transcriber.py` | `generate_violin_sheets(audio_input)` — Auxiliary violin sheet-music transcription helper. |

## Quick Start

```bash
pip install -r requirements.txt
python cli.py --help
python cli.py -i input/sample.wav -o output --vibe LOFI
```

## Notes

- Keep generated audio outputs and `stats_report.json` untracked.
- Zero hardcoded secrets or credentials exist in this repository.
