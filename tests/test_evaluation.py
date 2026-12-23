import numpy as np
from data.generate_data import VOWELS
from src.evaluation import score


def test_confusion_denominator():
    truth = np.array(VOWELS)
    pred = truth.copy()
    pred[1] = pred[0]
    result = score(truth, pred)
    assert result["Accuracy (%)"] == 80
    assert np.isclose(result["Macro F1 (%)"], 100 * (2 / 3 + 3) / 5)
    assert result["Errors (clips)"] == 1
