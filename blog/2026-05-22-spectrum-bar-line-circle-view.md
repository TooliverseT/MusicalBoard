---
title: "Bar, Line, and Circle: Three Views of the Same Vocal Spectrum"
date: 22 May 2026
tags: ["Vocal Spectrum"]
excerpt: "Choose a spectrum view for peaks, broad contour, or an overview. Understand log-band display aggregation, peak hold, and why changing views adds no independent vocal or formant measurement."
modified: 2026-12-04
---

[MusicalBoard Vocal Spectrum](/audio-spectrum-analyzer/) offers Bar, Line, and Circle views over the same underlying spectrum. Choose the display that makes your question easier to inspect. Switching views does not add a formant detector, pitch estimator, or vocal-health assessment.

## Bar: compare displayed bands

Bar displays magnitude as height across logarithmic frequency bands. The drawing aggregates FFT bins for its screen-width-dependent bands; a displayed bar is not necessarily one raw FFT bin. Narrowing Min–Max or changing the available width can change that aggregation. The [harmonic-bin experiment](/blog/2026-11-04-spectrum-harmonic-bin-alignment-test/) explains this extra layer.

<p class="mb-blog-image"><img src="/blog/assets/vocal_spectrum/vocal_spectrum_bar.png" alt="Vocal Spectrum in Bar view"></p>
<p align="center"><em>Bars show displayed frequency bands. Strong peaks can be harmonics or noise; their height does not identify healthy support or a singer's formant.</em></p>

Use Bar to locate prominent components. With a known F0, look for harmonics near its multiples, allowing for bin width and leakage. The tallest component need not be the fundamental. A strong 2–3 kHz band alone does not identify a resonance cluster or laryngeal position.

## Line: compare broad contour

Line connects displayed spectral levels, making the broad shape easier to follow. The connecting curve does not add frequency resolution between FFT bins. Vowel, loudness, microphone placement, and room conditions affect the contour; broad hills are not measured F1 or F2 values.

<p class="mb-blog-image"><img src="/blog/assets/vocal_spectrum/vocal_spectrum_line.png" alt="Vocal Spectrum in Line view"></p>
<p align="center"><em>Line emphasizes contour over separate bars. It connects display values rather than estimating formants.</em></p>

## Circle: compare the overall distribution

Circle maps frequency around the display and magnitude radially. Read the labels instead of assuming that left-to-right pitch intuition applies. It can provide an overview, but precise comparisons are often easier on the labeled horizontal views. A shape that looks smoother or more symmetrical is not a quality score.

<p class="mb-blog-image"><img src="/blog/assets/vocal_spectrum/vocal_spectrum_circle.png" alt="Vocal Spectrum in Circle view"></p>
<p align="center"><em>The radial view changes presentation, not the underlying acoustic evidence.</em></p>

## Keep settings constant across a comparison

Click a view button to change presentation. Min–Max and Spectrum floor select the content retained in the display/statistics. A higher floor-slider percentage includes weaker signal and noise. A 22 kHz maximum does not create frequencies above the recording's Nyquist limit or improve FFT resolution.

Peak-hold markers retain recent peaks for about 1.7 seconds, then decay. Their gap from current magnitudes reflects a recent change; it does not diagnose tension or unstable phonation. PEAK, LEVEL, CENTROID, and RMS use the same underlying statistics regardless of the selected view. See [readout definitions](/blog/2026-05-18-spectrum-peak-level-centroid-rms/).

On playback, choose corresponding segments in original takes, match microphone and display settings, and listen. A spectrum change at a register transition can also reflect vowel or level. Two graphs changing together cannot establish the physiological cause.

## Related guides and references

- [Reading a vocal spectrum](/blog/2026-05-09-vocal-spectrum/) — harmonics and interpretation limits.
- [Frequency range and floor](/blog/2026-05-23-spectrum-frequency-range-sensitivity/) — selecting retained content.
- [AnalyserNode frequency data, MDN](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getFloatFrequencyData) — browser FFT data. The view aggregation and peak-hold behavior were checked against `src/tools/amplitude_visualizer.rs` on December 4, 2026.
