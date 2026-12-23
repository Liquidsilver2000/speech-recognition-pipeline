# Speech Recognition Pipeline · quality review

**READY FOR OWNER REVIEW** · 2026-12-21 · Windows x64, CPython 3.11.16. Independent source copy, one freshly installed project environment and a fresh notebook kernel. No Git revision was created. Linux execution was outside the observed environment.

| Check | Expected | Observed | Status | Evidence |
|---|---|---|---|---|
| installation | Install from pinned development requirements | pip install -r requirements-dev.txt | PASS | requirements-dev.txt |
| dependencies | Compatible installation | python -m pip check | PASS | No broken requirements found |
| syntax | Compilable Python | python -m compileall -q app.py src data tests | PASS | Source tree |
| pytest | Project-specific assertions pass | 6 passed in 2.83s | PASS | tests/ |
| ruff | Clean static checks | python -m ruff check . | PASS | Source and notebook |
| notebook | Generation through guided evaluation executes | Fresh kernel executed exploratory_analysis.ipynb | PASS | notebooks/verify.py |
| results | Fixed-sample comparison | Seed 42, scale 1; current and guided settings below | PASS | src/model.py |
| launch | Local service responds | http://127.0.0.1:8519 | PASS | Streamlit health endpoint |
| desktop | 1440 × 900 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-desktop.png |
| mobile | 390 × 844 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-mobile.png |
| server_log | No uncaught application error | Inspected server output | PASS | Isolated launch |

## Numerical audit

On the five-label hand example, four correct calls give 80% accuracy and 73.33% macro F1. In the default held-out set the SVM makes 7 errors in 120 clips, independently giving 113/120 = 94.17% accuracy. Six test speakers have no overlap with training. Stable clip selection across workflow stages repaired a stale settings download observed in the first browser run.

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

## Interaction and repository review

AppTest changes the seed, decision and detail selection, visits every stage, then verifies the restored default KPIs. Export tests compare selected keys and values after a CSV round trip and parse the JSON settings. Browser checks use reduced motion and verify page width at each stage. The source copy runs without neighboring projects, credentials or downloaded runtime data. Local documentation and screenshot links are relative.

## Findings

No blocking failure remains in the executed checks.

The earlier cross-project placeholder tests and results are superseded. Remaining modeling limits: Five isolated synthetic sounds constitute the entire vocabulary. There is no continuous transcription or evaluation on human voices.

## Browser downloads and boundaries

Chromium changed the decision to **10 dB SNR** and selected **S03**. The downloaded JSON reproduced the three displayed metrics (89.1, 89.2, 13.0). All 20 downloaded CSV rows matched a fresh calculation, including column values, ordering and IDs. Reset restored the original three values and the All selection. Chromium played the synthesized WAV and advanced the audio position.

Scale 0.5 with seed 0 generated 240 records. Scale 2 with seed 99999 generated 960. The most stressful decision option ran at both ends of the numerical control. The output contained 60 and 240 detail rows respectively.

## Reproduction

Windows 11 build 26300, AMD64. Run these commands from this project’s root using its installed environment. The clean-source audit used the same interpreter against a temporary copy.

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe notebooks/verify.py
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8519
```

All relative Markdown file links and the three PNG dimensions were verified. The application disables Streamlit usage telemetry in its local config. Desktop and mobile denote Chromium viewport sizes. Native mobile devices, screen readers and Linux were outside the test matrix.
