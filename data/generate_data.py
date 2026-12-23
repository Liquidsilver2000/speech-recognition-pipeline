from types import SimpleNamespace
import numpy as np
import pandas as pd
from scipy.signal import iirpeak, lfilter

RATE = 16000
VOWELS = ["A", "E", "I", "O", "U"]
FORMANTS = [(750, 1300), (510, 1850), (320, 2220), (520, 920), (360, 850)]


def generate(seed: int = 42, scale: float = 1.0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for speaker in range(round(24 * scale)):
        tract = rng.normal(1, 0.11)
        pitch = rng.uniform(95, 210)
        for vowel, (f1, f2) in zip(VOWELS, FORMANTS):
            for take in range(4):
                rows.append(
                    (
                        f"S{speaker:02}",
                        vowel,
                        f"S{speaker:02}-{vowel}-{take}",
                        pitch * rng.uniform(0.9, 1.1),
                        f1 * tract * rng.uniform(0.88, 1.12),
                        f2 * tract * rng.uniform(0.91, 1.09),
                        rng.uniform(0.19, 0.29),
                        int(rng.integers(2**31)),
                    )
                )
    return pd.DataFrame(
        rows,
        columns=[
            "speaker",
            "vowel",
            "clip_id",
            "pitch",
            "formant1",
            "formant2",
            "duration",
            "noise_seed",
        ],
    )


def synthesize(
    row: SimpleNamespace, pitch_percent: int = 100, snr: float | None = None
) -> np.ndarray:
    t = np.arange(round(RATE * row.duration)) / RATE
    cycles = row.pitch * pitch_percent / 100 * (t + 0.0004 * np.sin(2 * np.pi * 5 * t))
    source = np.diff(np.floor(cycles), prepend=-1)
    signal = np.zeros_like(t)
    for center, bandwidth, weight in [
        (row.formant1, 95, 1.0),
        (row.formant2, 120, 0.8),
        (2800, 150, 0.25),
    ]:
        b, a = iirpeak(center, center / bandwidth, fs=RATE)
        signal += weight * lfilter(b, a, source)
    signal *= np.minimum(1, np.minimum(t, t[-1] - t) / 0.02)
    if snr is not None:
        noise = np.random.default_rng(row.noise_seed).normal(size=len(signal))
        signal += noise * np.sqrt(np.mean(signal**2) / np.mean(noise**2)) * 10 ** (-snr / 20)
    return 0.92 * signal / max(np.max(np.abs(signal)), 1e-12)
