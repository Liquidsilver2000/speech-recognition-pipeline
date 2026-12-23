import numpy as np
import pandas as pd
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from src.evaluation import score
from src.acoustics import features
from data.generate_data import synthesize


def train(features: np.ndarray, labels: pd.Series) -> tuple:
    scaler = StandardScaler().fit(features)
    x = scaler.transform(features)
    classifier = SVC(C=3).fit(x, labels)
    classes = classifier.classes_
    centroids = np.stack([x[labels == label].mean(axis=0) for label in classes])
    return scaler, classifier, classes, centroids


def analyze(prepared: dict, decision: str, setting: int) -> dict:
    test = prepared["test"].copy()
    snr = None if decision == "Clean audio" else int(decision.split()[0])
    x = np.stack([features(synthesize(r, setting, snr)) for r in test.itertuples()])
    scaler, classifier, classes, centroids = prepared["models"]
    z = scaler.transform(x)
    test["prediction"] = classifier.predict(z)
    test["baseline"] = classes[
        np.linalg.norm(z[:, None, :] - centroids[None, :, :], axis=2).argmin(axis=1)
    ]
    return dict(
        detail=test,
        comparison=pd.DataFrame(
            [score(test.vowel, test[col]) for col in ["prediction", "baseline"]],
            index=["Spectral SVM", "Nearest centroid"],
        ),
        pitch=setting,
        snr=snr,
    )
