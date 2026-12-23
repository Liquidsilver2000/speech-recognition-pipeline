# Methodology

At default scale, 24 fictional speakers each produce four examples per vowel at 16 kHz. Pitch, formant centers, source vibration and duration vary across clips. Resonant filters shape a harmonic pulse train. All waveforms are synthesized locally.

Reserve six complete speakers. Extract 24 log-compressed energy bands from 512-sample Hann windows with a 128-sample hop. Normalize using only training features. Silence yields finite zero features.

Fit a radial-basis SVM on clean training-speaker features. Compare nearest class centroid in the same standardized space. Reuse both fitted models while varying noise or pitch for the same held-out clips. Noise power scales to the requested SNR before peak-normalized playback.

Macro F1 averages 2TP/(2TP+FP+FN) over the five classes. Accuracy uses all held-out clips as denominator. Errors count incorrect labels. Playback normalization preserves signal-to-noise ratio.

Spectral bands that distinguish adjacent vowel-like categories can blur under noise or a large pitch shift. Inspect the confusion counts and listen to the selected clip.

Five isolated synthetic sounds constitute the entire vocabulary. There is no continuous transcription or evaluation on human voices.
