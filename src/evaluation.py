from sklearn.metrics import f1_score, accuracy_score
from data.generate_data import VOWELS


def score(truth, predicted) -> dict:
    return {
        "Macro F1 (%)": 100
        * f1_score(truth, predicted, labels=VOWELS, average="macro", zero_division=0),
        "Accuracy (%)": 100 * accuracy_score(truth, predicted),
        "Errors (clips)": int((truth != predicted).sum()),
    }
