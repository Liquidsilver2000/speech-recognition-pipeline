import pandas as pd
import plotly.express as px
import streamlit as st

TITLE = "Speech Recognition Pipeline"
SERIES = "Synthetic acoustics"
QUESTION = "Which isolated vowel sounds survive a noisy channel for previously unseen speakers?"
ACTION = "Compare clean audio with 10 dB SNR for the same held-out speakers, then play a clip."
SUMMARY = "Generate short harmonic speech-like sounds and classify their spectral envelopes into five vowel-like categories."
DATA = "At default scale, 24 fictional speakers each produce four examples per vowel at 16 kHz. Pitch, formant centers, source vibration and duration vary across clips. Resonant filters shape a harmonic pulse train. All waveforms are synthesized locally."
PREP = "Reserve six complete speakers. Extract 24 log-compressed energy bands from 512-sample Hann windows with a 128-sample hop. Normalize using only training features. Silence yields finite zero features."
METHOD = "Fit a radial-basis SVM on clean training-speaker features. Compare nearest class centroid in the same standardized space. Reuse both fitted models while varying noise or pitch for the same held-out clips. Noise power scales to the requested SNR before peak-normalized playback."
INSIGHT = "Spectral bands that distinguish adjacent vowel-like categories can blur under noise or a large pitch shift. Inspect the confusion counts and listen to the selected clip."
LIMIT = "Five isolated synthetic sounds constitute the entire vocabulary. There is no continuous transcription or evaluation on human voices."
FUTURE = "Add synthetic diphthongs and compare noise-augmented training."
DECISION = "Held-out audio condition"
OPTIONS = ["Clean audio", "10 dB SNR", "0 dB SNR", "-5 dB SNR"]
SETTING = "Held-out pitch (% of original)"
RANGE = [70, 140, 100, 5]
SELECT = "speaker"
FILTER = "Held-out speaker"
DIGITS = 1


def preview(prepared):
    return prepared["training_features"]


def explore(raw: pd.DataFrame):
    st.plotly_chart(
        px.scatter(
            raw,
            x="formant1",
            y="formant2",
            color="vowel",
            title="Synthesis formants (Hz)",
        )
    )


def interpret(result: dict) -> str:
    scores = result["comparison"]
    return f"On {len(result['detail'])} clips from {result['detail'].speaker.nunique()} held-out speakers, spectral classification scored {scores.iloc[0, 0]:.1f}% macro F1 with {scores.iloc[0, 2]:.0f} errors; the centroid baseline scored {scores.iloc[1, 0]:.1f}%."
