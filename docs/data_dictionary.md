# Data dictionary

`speaker`, `clip_id` are synthetic identifiers. `vowel` is the class label. `pitch`, `formant1`, `formant2` are synthesis parameters in Hz. `duration` is seconds. `noise_seed` fixes a noise realization. Only waveform-derived `band_01` through `band_24` enter classifiers; these are log relative spectral energies in geometric bands from 130 to 4,500 Hz. `prediction` and `baseline` are predicted vowel labels.
