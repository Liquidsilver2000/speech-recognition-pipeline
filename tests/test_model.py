import numpy as np
from data.generate_data import generate, synthesize, RATE
from src.preprocessing import prepare, features
from src.model import analyze


def test_audio_features_silence_and_duration():
    row = generate().iloc[0]
    for snr in (None, 10, -5):
        audio = synthesize(row, 100, snr)
        assert len(audio) == round(row.duration * RATE)
        assert np.abs(audio).max() <= 1
        assert np.isfinite(features(audio)).all()
    assert np.isfinite(features(np.zeros(100))).all()


def test_disjoint_speakers_and_identical_clips():
    p = prepare(generate())
    assert not p["train_speakers"].intersection(p["test"].speaker)
    assert p["test"].speaker.nunique() == 6
    clean = analyze(p, "Clean audio", 100)
    noisy = analyze(p, "10 dB SNR", 100)
    assert clean["detail"].clip_id.equals(noisy["detail"].clip_id)
