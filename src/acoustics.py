import numpy as np
from data.generate_data import RATE


def spectrum(signal: np.ndarray) -> tuple:
    windows = np.lib.stride_tricks.sliding_window_view(
        np.pad(signal, (0, max(0, 512 - len(signal)))), 512
    )[::128]
    power = np.abs(np.fft.rfft(windows * np.hanning(512), axis=1)) ** 2
    return np.fft.rfftfreq(512, 1 / RATE), power.T


def features(signal: np.ndarray) -> np.ndarray:
    hz, power = spectrum(signal)
    energy = power.mean(axis=1)
    edges = np.geomspace(130, 4500, 25)
    bands = np.array([energy[(hz >= a) & (hz < b)].sum() for a, b in zip(edges[:-1], edges[1:])])
    return np.log1p(1000 * bands / max(bands.sum(), 1e-12))
