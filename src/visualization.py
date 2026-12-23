import io
import wave
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
from sklearn.metrics import confusion_matrix
from data.generate_data import RATE, VOWELS, synthesize
from src.acoustics import spectrum


def charts(result: dict, view: pd.DataFrame, stage: str):
    clip = st.session_state.extra
    row = view[view.clip_id == clip].iloc[0]
    signal = synthesize(row, result["pitch"], result["snr"])
    stream = io.BytesIO()
    with wave.open(stream, "wb") as wav:
        wav.setparams((1, 2, RATE, len(signal), "NONE", "PCM"))
        wav.writeframes((32767 * signal).astype("<i2").tobytes())
    st.caption(
        f"Synthesized audio · {row.speaker} · label {row.vowel} · classified {row.prediction}"
    )
    st.audio(stream.getvalue(), format="audio/wav")
    st.plotly_chart(
        px.line(
            x=np.arange(len(signal)) / RATE,
            y=signal,
            title="Waveform · normalized playback",
            labels={"x": "Time (s)", "y": "Amplitude"},
        )
    )
    hz, power = spectrum(signal)
    db = 10 * np.log10(np.maximum(power, 1e-12) / max(power.max(), 1e-12))
    st.plotly_chart(
        px.imshow(
            db.clip(-70, 0),
            origin="lower",
            aspect="auto",
            x=(np.arange(db.shape[1]) * 128 + 256) / RATE,
            y=hz,
            color_continuous_scale="Teal",
            labels={"x": "Time (s)", "y": "Frequency (Hz)", "color": "dB"},
            title="Short-time spectrogram",
        )
    )
    if stage != "Executive overview":
        st.plotly_chart(
            px.line(
                x=hz,
                y=power.mean(axis=1),
                title="Mean frequency spectrum",
                labels={"x": "Frequency (Hz)", "y": "Power"},
            )
        )
    cm = confusion_matrix(view.vowel, view.prediction, labels=VOWELS)
    st.plotly_chart(
        px.imshow(
            cm,
            text_auto=True,
            x=VOWELS,
            y=VOWELS,
            title="Selected speakers · recognition counts",
            labels={"x": "Predicted", "y": "True"},
        )
    )
    st.dataframe(pd.DataFrame(cm, index=VOWELS, columns=VOWELS))
