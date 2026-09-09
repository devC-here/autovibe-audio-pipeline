# AutoVibe: Feature-Driven Audio DSP Pipeline

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)](https://python.org)
[![Spotify Pedalboard](https://img.shields.io/badge/Spotify-Pedalboard-1DB954?logo=spotify&logoColor=white)](https://github.com/spotify/pedalboard)
[![Librosa](https://img.shields.io/badge/Audio-Librosa-FF6F00)](https://librosa.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An intelligent Python audio engineering pipeline that analyzes the acoustic DNA of songs (tempo, brightness, RMS energy) and dynamically routes them into studio-grade VST effect chains without requiring manual tweaking.

---

## 🧠 The Philosophy: Brain + Muscles

Instead of applying static, one-size-fits-all filters to music, **AutoVibe** uses a two-stage architecture:

```
[Raw Audio Track]
       │
       ▼
 ┌───────────────┐
 │ Acoustic DNA  │  ◄── Librosa (BPM, Spectral Centroid, RMS, Zero-Crossing)
 └───────┬───────┘
         │
 ┌───────▼───────────────┐
 │ Decision Router Logic │
 └───┬───────┬───────┬───┘
     │       │       │
     ▼       ▼       ▼
   Lo-Fi   Slowed   Bass
   Chain   Reverb   Boost
     │       │       │
     └───────┼───────┘
             ▼
 ┌───────────────────────┐
 │ Spotify Pedalboard    │  ◄── Studio-grade VST DSP Engines + Peak Limiting
 └───────────┬───────────┘
             ▼
   [Rendered Vibe Audio]
```

---

## 🎛️ Vibe Architectures

| Vibe | Trigger Condition | DSP Effects Chain |
| :--- | :--- | :--- |
| **`LOFI`** | BPM < 105 & Brightness < 2500 Hz | Lowpass (1500Hz) + Tape Chorus Wobble + 12-bit Bitcrush + Peak Limiter |
| **`SLOWED_REVERB`** | BPM < 120 | 10% Speed/Pitch Down + Glue Compressor + Room Reverb (0.9 size, 35% wet) + Ceiling Limiter |
| **`BASS_BOOST`** | High Energy / Up-tempo | Subsonic Highpass (30Hz) + 60Hz Peak Boost (+6dB) + Compressor + 2dB Gain Push + Limiter |

---

## 📁 Project Structure

```
autovibe-audio-pipeline/
├── autovibe/
│   ├── __init__.py        # Package interface
│   ├── analyzer.py        # Librosa acoustic feature extractor
│   ├── dsp.py             # Spotify Pedalboard VST effect chains
│   └── pipeline.py        # Decision router and audio processor
├── tools/
│   └── sheet_transcriber.py # Audio melody to MusicXML sheet music
├── input/                 # Put your raw audio tracks here
├── output/                # Rendered vibe files appear here
├── cli.py                 # Full CLI command-line runner
├── requirements.txt       # Dependencies
└── README.md
```

---

## 🚀 Quickstart

### 1. Installation

```bash
git clone https://github.com/your-username/autovibe-audio-pipeline.git
cd autovibe-audio-pipeline
pip install -r requirements.txt
```

### 2. Process a Single Track

```bash
python cli.py --input song.mp3
```

### 3. Batch Process a Folder

Place songs into `input/` and run:

```bash
python cli.py --batch input/
```

### 4. Force a Specific Aesthetic

```bash
python cli.py --input song.mp3 --vibe SLOWED_REVERB
```

### 5. Generate Acoustic Metrics Only (No Audio Render)

```bash
python cli.py --batch input/ --analyze-only --report acoustic_report.json
```

---

## 📄 License

MIT License. Feel free to use in personal music production, streaming bots, or audio research.
