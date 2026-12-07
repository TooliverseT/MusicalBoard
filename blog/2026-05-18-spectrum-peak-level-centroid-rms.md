---
title: "Vocal Spectrum Readouts: Exact PEAK, LEVEL, CENTROID, and RMS Definitions"
date: 18 May 2026
tags: ["Vocal Spectrum"]
excerpt: "See which FFT bins enter each readout, why the peak need not be F0, how floor and range affect the statistics, and what the 1.7-second peak hold represents."
modified: 2026-12-04
---

[Vocal Spectrum](/audio-spectrum-analyzer/) summarizes retained FFT bins in four readouts. **These are measurements of a selected digital spectrum, not voice-quality or breath-support scores.** This guide gives the implementation's definitions; the [spectrum introduction](/blog/2026-05-09-vocal-spectrum/) explains harmonics and interpretation.

## Which bins enter the calculation?

Min–Max selects a frequency band. Spectrum floor removes components below the cutoff. A higher floor-slider percentage lowers that cutoff, from approximately −30 dB at 0% to −75 dB at 100%, including more weak bins. The percentage does not set microphone gain or clean background noise.

For a spectrum of N bins and sample rate Fs, this implementation labels bin i as `(i + 0.5) × Fs / (2N)`. That is the app's plotting/statistics label convention, not an interpolated estimate of a sinusoid's true frequency. Live analysis uses a 4096-point AnalyserNode; the uploaded-audio FFT path uses 2048 points. Binning, windowing, and smoothing affect comparisons.

Only finite bins in the selected band at or above the floor enter the statistics. Their dB values are converted to linear magnitudes `a = 10^(dB/20)`. If none qualify, the statistics have no result rather than a measured vocal silence level.

<p class="mb-blog-image"><img src="/blog/assets/vocal_spectrum/vocal_spectrum.png" alt="Vocal Spectrum frequency plot and four readouts"></p>
<p align="center"><em>The readouts use selected retained bins. The graph is not a calibrated acoustic loudness or health measurement.</em></p>

## PEAK and LEVEL

**PEAK** is the frequency label of the eligible bin with the largest magnitude. **LEVEL** is its dB value. A stronger harmonic or noise component can move PEAK without changing the source's fundamental. It is not a reliable melody tracker; use the pitch monitor and a reference note for that question.

LEVEL is one bin's digital level. It is not a time-domain clipping detector and cannot establish an appropriate input-gain target by itself. If you hear distortion, check the source recording and input controls; [Mic & Room Diagnostics](/mic-room-diagnostics/) checks near-full-scale samples separately. Spectrum floor does not lower captured level.

## CENTROID

CENTROID is the linear-magnitude-weighted mean frequency:

`sum(a[i] × frequency[i]) / sum(a[i])`

It describes the balance of retained components and is often associated with brightness under comparable conditions. It is neither F0 nor a measured formant. Pitch, vowel, microphone, noise, band, and floor can all move it. A high value is not universally better, and a pitch rise does not guarantee a centroid rise.

<p class="mb-blog-image"><img src="/blog/assets/vocal_spectrum/centroid_comparison_low.png" alt="Example spectrum with a lower centroid"></p>
<p class="mb-blog-image"><img src="/blog/assets/vocal_spectrum/centroid_comparison_high.png" alt="Example spectrum with a higher centroid"></p>
<p align="center"><em>These views illustrate different distributions. They do not establish that higher notes always have a higher centroid or that one voice is healthier.</em></p>

## RMS

The displayed RMS is `20 × log₁₀(sqrt(sum(a[i]²) / count))` for those retained bins. It is **not waveform RMS, SPL, or LUFS**. Adding many weak bins can lower this average even though no source audio changed. It does not measure how well a note is supported.

The [floor-sweep experiment](/blog/2026-11-27-spectrum-floor-rms-centroid-test/) supplies synthetic FFT-bin inputs, outputs, and a reproduction program. It shows why including weak high-frequency components can raise CENTROID while lowering RMS, and why including weak low-frequency components can move CENTROID the other way. It tests the calculation, not live vocal physiology or calibrated recording levels.

## Peak hold

The display's recent peaks hold for about 1.7 seconds, then decay gradually. This retains a brief visual history of transients across Bar, Line, and Circle views. A gap between a current bar and its hold marker says the displayed component has fallen since a recent peak. It does not establish unstable phonation, tension, or inadequate support.

## Compare the same question under fixed settings

Choose corresponding short segments of original takes and keep Min–Max, Spectrum floor, microphone position, and gain similar. If you compare live input with an upload, note the different FFT paths. Listen before interpreting consonant or register changes; no prescribed bar height or centroid defines a correct singing sound.

The [harmonic-bin experiment](/blog/2026-11-04-spectrum-harmonic-bin-alignment-test/) explains bin labels and harmonic dominance. The [display-view guide](/blog/2026-05-22-spectrum-bar-line-circle-view/) and [range/floor guide](/blog/2026-05-23-spectrum-frequency-range-sensitivity/) answer separate interface questions.

## References

- [Spectral centroid](https://en.wikipedia.org/wiki/Spectral_centroid) — general definition.
- [AnalyserNode frequency data, MDN](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getFloatFrequencyData) — browser spectrum data.
- [dBFS](https://en.wikipedia.org/wiki/DBFS) — digital-reference terminology.
- Implementation checked in `src/tools/amplitude_visualizer.rs` on December 4, 2026; the floor-sweep and harmonic-bin experiments above provide reproducible app-specific examples.
