import numpy as np
import pandas as pd
from data.generate_data import synthesize
from src.model import train
from src.acoustics import features


def prepare(raw: pd.DataFrame) -> dict:
    ids = raw.speaker.unique()
    holdout = set(np.random.default_rng(17).permutation(ids)[: max(1, len(ids) // 4)])
    train_rows = raw[~raw.speaker.isin(holdout)]
    audio_features = np.stack([features(synthesize(r)) for r in train_rows.itertuples()])
    fitted = train(audio_features, train_rows.vowel)
    df = pd.DataFrame(
        audio_features, columns=[f"band_{i + 1:02}" for i in range(audio_features.shape[1])]
    )
    return dict(
        models=fitted,
        test=raw[raw.speaker.isin(holdout)].copy(),
        train_speakers=set(train_rows.speaker),
        training_features=df,
    )
