from pedalboard import (
    Pedalboard, Reverb, Compressor, LowpassFilter,
    Gain, Bitcrush, Limiter, HighpassFilter, PeakFilter, Chorus
)

def create_lofi_board() -> Pedalboard:
    """Lo-Fi aesthetic chain: Lowpass filter + vintage tape chorus + 12-bit crush + safety limiter."""
    return Pedalboard([
        LowpassFilter(cutoff_frequency_hz=1500),
        Chorus(depth=0.1, rate_hz=0.5),      # Subtle vintage tape-style pitch wobble
        Bitcrush(bit_depth=12),              # Warm retro sampler grit
        Limiter(threshold_db=-0.1)           # Prevent digital clipping
    ])

def create_slowed_reverb_board() -> Pedalboard:
    """Slowed + Reverb chain: Glue compressor + wide cinematic room reverb + safety ceiling."""
    return Pedalboard([
        Compressor(threshold_db=-15, ratio=3.0),
        Reverb(room_size=0.9, wet_level=0.35), # Expansive cathedral ambience
        Limiter(threshold_db=-0.1)
    ])

def create_bass_boost_board() -> Pedalboard:
    """Club bass boost chain: Subsonic highpass + 60Hz peak punch + punch compressor + gain push."""
    return Pedalboard([
        HighpassFilter(cutoff_frequency_hz=30),       # Clear sub-rumble and mud
        PeakFilter(cutoff_frequency_hz=60, gain_db=6), # Tight, targeted kick/bass punch
        Compressor(threshold_db=-12, ratio=4.0),       # Glue and control dynamics
        Gain(gain_db=2.0),                            # Perceived volume push
        Limiter(threshold_db=-0.1)                    # Zero-overshoot safety limiter
    ])
