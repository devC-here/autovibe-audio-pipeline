import os
from dataclasses import dataclass, asdict
import numpy as np
import librosa

@dataclass
class AudioStats:
    filename: str
    peak_amplitude: float
    avg_loudness_rms: float
    brightness_hz: float
    tempo_bpm: float
    clipping_risk: str

    def to_dict(self):
        return asdict(self)

class AudioAnalyzer:
    """Extracts technical and musical metrics from audio files using librosa."""

    @staticmethod
    def analyze(file_path: str) -> AudioStats:
        """Loads and computes acoustic characteristics for decision routing."""
        y, sr = librosa.load(file_path)

        # 1. Peak Amplitude
        peak = float(np.max(np.abs(y)))

        # 2. RMS Loudness Energy
        rms = float(np.mean(librosa.feature.rms(y=y)))

        # 3. Spectral Centroid (Perceived Brightness)
        brightness = float(np.mean(librosa.feature.spectral_centroid(y=y, sr=sr)))

        # 4. Zero Crossing Rate
        zcr = float(np.mean(librosa.feature.zero_crossing_rate(y=y)))

        # 5. Estimated Tempo (BPM)
        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
        actual_tempo = float(tempo[0] if isinstance(tempo, (np.ndarray, list)) else tempo)

        return AudioStats(
            filename=os.path.basename(file_path),
            peak_amplitude=round(peak, 3),
            avg_loudness_rms=round(rms, 4),
            brightness_hz=round(brightness, 1),
            tempo_bpm=round(actual_tempo, 1),
            clipping_risk="HIGH" if peak > 0.98 else "SAFE"
        )
