# Speech Recognition Pipeline

Which isolated vowel sounds survive a noisy channel for previously unseen speakers? Compare clean audio with 10 dB SNR for the same held-out speakers, then play a clip.

**Author** Sital Nayee · Constellations of Intelligence · Synthetic demonstration

## Executive summary

Generate short harmonic speech-like sounds and classify their spectral envelopes into five vowel-like categories. Spectral bands that distinguish adjacent vowel-like categories can blur under noise or a large pitch shift. Inspect the confusion counts and listen to the selected clip.

## Data and analytical workflow

At default scale, 24 fictional speakers each produce four examples per vowel at 16 kHz. Pitch, formant centers, source vibration and duration vary across clips. Resonant filters shape a harmonic pulse train. All waveforms are synthesized locally.

Reserve six complete speakers. Extract 24 log-compressed energy bands from 512-sample Hann windows with a 128-sample hop. Normalize using only training features. Silence yields finite zero features. Fit a radial-basis SVM on clean training-speaker features. Compare nearest class centroid in the same standardized space. Reuse both fitted models while varying noise or pitch for the same held-out clips. Noise power scales to the requested SNR before peak-normalized playback.

```mermaid
flowchart LR
  A[Synthetic inputs] --> B[Preparation] --> C[Model and baseline] --> D[Evaluation] --> E[Scenario comparison]
```

Use Scenario controls to set the seed, scale and decision. Workflow opens nine analysis stages. The detail selector filters the plots and exported CSV. JSON records the run settings. View Case Study explains the current result.

## Installation and launch

Use Python 3.11 from the repository root. Dependencies are pinned in the requirements files.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python -m streamlit run app.py --server.port 8519
```

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py --server.port 8519
```

## Testing

Activate the environment (PowerShell: `.\.venv\Scripts\Activate.ps1`) and run from this directory. The notebook also supports a kernel started in `notebooks/`.

```sh
python -m pip check
python -m pytest -q
python -m ruff check .
python notebooks/verify.py
```

## Architecture

Streamlit serves the dashboard from `app.py` using the local `.streamlit/` theme. NumPy and pandas power `data/` and `src/`. Plotly draws interactive views. SciPy synthesizes resonant audio and scikit-learn fits the SVM. `tests/` exercises algorithms and UI behavior. `notebooks/` reproduces the analysis. `assets/screenshots/` contains browser evidence when captured.

## Limitations and future work

Five isolated synthetic sounds constitute the entire vocabulary. There is no continuous transcription or evaluation on human voices. Add synthetic diphthongs and compare noise-augmented training.

[Methodology](docs/methodology.md) · [Field dictionary](docs/data_dictionary.md) · [Validation report](QA_REPORT.md)

## Reproduced findings

Python 3.11, seed 42, scale 1, default held-out pitch (% of original).

```text
480 generated rows
Clean audio
On 120 clips from 6 held-out speakers, spectral classification scored 94.2% macro F1 with 7 errors; the centroid baseline scored 95.0%.
                  Macro F1 (%)  Accuracy (%)  Errors (clips)
Spectral SVM           94.2095       94.1667               7
Nearest centroid       94.9801       95.0000               6
10 dB SNR
On 120 clips from 6 held-out speakers, spectral classification scored 89.1% macro F1 with 13 errors; the centroid baseline scored 88.9%.
                  Macro F1 (%)  Accuracy (%)  Errors (clips)
Spectral SVM           89.0627       89.1667              13
Nearest centroid       88.8746       89.1667              13
```

![Dashboard at desktop width](assets/screenshots/dashboard-desktop.png)

[Mobile dashboard](assets/screenshots/dashboard-mobile.png) · [Guided comparison](assets/screenshots/guided-comparison.png)
