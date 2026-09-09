import os
from pedalboard.io import AudioFile
from .analyzer import AudioAnalyzer, AudioStats
from .dsp import create_lofi_board, create_slowed_reverb_board, create_bass_boost_board

class AutoVibePipeline:
    """Intelligent audio processor that classifies audio characteristics and renders tailored vibe mixes."""

    def __init__(self, output_dir: str = "output"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        self.analyzer = AudioAnalyzer()

    def determine_vibe(self, stats: AudioStats) -> str:
        """Heuristic decision tree based on musical tempo and spectral brightness."""
        if stats.tempo_bpm < 105 and stats.brightness_hz < 2500:
            return "LOFI"
        elif stats.tempo_bpm < 120:
            return "SLOWED_REVERB"
        else:
            return "BASS_BOOST"

    def process_track(self, input_path: str, forced_vibe: str = None) -> tuple[str, str, AudioStats]:
        """
        Analyzes audio file, routes to the appropriate DSP chain, and outputs rendered audio.
        Returns (output_path, vibe_name, audio_stats).
        """
        if not os.path.isfile(input_path):
            raise FileNotFoundError(f"Audio file not found: {input_path}")

        stats = self.analyzer.analyze(input_path)
        vibe = forced_vibe.upper() if forced_vibe else self.determine_vibe(stats)

        # Select corresponding DSP chain
        if vibe == "LOFI":
            board = create_lofi_board()
            speed_ratio = 1.0
        elif vibe == "SLOWED_REVERB":
            board = create_slowed_reverb_board()
            speed_ratio = 0.9  # 10% pitch/tempo down
        elif vibe == "BASS_BOOST":
            board = create_bass_boost_board()
            speed_ratio = 1.0
        else:
            raise ValueError(f"Unknown vibe: {vibe}. Choose from LOFI, SLOWED_REVERB, BASS_BOOST")

        base_name = os.path.splitext(os.path.basename(input_path))[0]
        output_filename = f"VIBE_{vibe}_{base_name}.wav"
        output_path = os.path.join(self.output_dir, output_filename)

        with AudioFile(input_path) as f:
            audio = f.read(f.frames)
            effective_sr = int(f.samplerate * speed_ratio)
            effected_audio = board(audio, f.samplerate)

            with AudioFile(output_path, 'w', effective_sr, f.num_channels) as out:
                out.write(effected_audio)

        return output_path, vibe, stats
