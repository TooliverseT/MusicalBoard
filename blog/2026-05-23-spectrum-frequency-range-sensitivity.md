---
title: "Vocal Spectrum Settings: Frequency Range and Spectrum Floor"
date: 23 May 2026
tags: ["Vocal Spectrum"]
excerpt: "Choose Min–Max and the floor cutoff for the components you want to inspect. Keep them fixed across takes, account for Nyquist, and distinguish display filtering from recording gain or noise reduction."
modified: 2026-12-04
---

Min–Max chooses which frequency band you inspect in [Vocal Spectrum](/audio-spectrum-analyzer/). Spectrum floor chooses which weak bins remain in its display and statistics. **Neither changes the captured recording, microphone gain, or the pitch detector.**

## Choose the band from the signal question

The menus offer 20, 40, 60, 80, 125, 200, 250, 500, 750, 1000, 1500, 2000, 3000, 4000, 6000, 8000, 12000, 16000, and 22000 Hz. Min must be below Max. The default is 80 Hz–16 kHz, a starting view rather than the complete range of every human voice or listener.

The recording's sample rate limits the available spectrum to its Nyquist frequency, half the rate. A 16 kHz recording cannot supply actual components above 8 kHz merely because you choose a wider display. Changing the viewing band also does not improve the underlying FFT resolution.

| Question | Example view | Limitation |
|---|---|---|
| Compare known F0 and lower harmonics | 80–1000 Hz | A lower F0 or a higher harmonic may fall outside |
| Inspect low-frequency hum or handling sound | 20–500 Hz | Peaks do not identify the source automatically |
| Inspect a recorded consonant burst | 3000–16000 Hz | Sibilance has no universal band boundary; listen too |
| Compare broad spectral distribution | 80–8000 Hz | This does not estimate formants |
| Look for components outside the default | 20–22000 Hz | Only available recorded bandwidth can be shown |

These are example views, not optimized presets for a voice type. Choose the notes and components you actually want to inspect. A VOICE label from the Range Map cannot establish the correct spectrum limits. Harmonics extend above the fundamental, and basses or other singers may produce notes below the default minimum.

## What the floor percentage does

The slider is **0–100%**, with a default near the midpoint. It maps the display/statistics cutoff from about **−30 dB at 0%** to **−75 dB at 100%**; 50% is about −52.5 dB. Higher percentage means more weak components qualify, including background or microphone noise. Lower percentage hides weak content without removing it from the audio.

Do not treat a nearly empty graph as a noise-free recording. A higher cutoff can hide both unwanted noise and quiet vocal components. Conversely, a lower cutoff can expose noise without changing the microphone's actual quality.

## A repeatable settings check

1. Load a short original take or use the microphone. Begin at the default band and floor.
2. Listen to a held vowel, a consonant, and a silence segment. Choose the band for one of those questions.
3. Move the floor to learn which components disappear. Then select a fixed value before comparing another take.
4. Record the band, floor, input conditions, and whether the source was live or uploaded. Compare corresponding segments under those settings.

This is an inspection workflow, not a tested singing intervention. No room, device, or voice category guarantees that a fixed percentage produces a clean trace.

## The readouts change with the selected bins

PEAK and LEVEL describe the strongest eligible bin; CENTROID weights eligible frequencies by linear magnitude; RMS averages squared retained magnitudes before conversion to dB. Changing band or floor can move the numbers for identical audio. The [floor-sweep experiment](/blog/2026-11-27-spectrum-floor-rms-centroid-test/) supplies reproducible examples. The [readout guide](/blog/2026-05-18-spectrum-peak-level-centroid-rms/) gives the exact definitions.

Pitch gate on [Vocal Pitch Monitor](/vocal-pitch-monitor/) controls a different pipeline. Matching percentages across those sliders does not match their effects. For missing pitch, check the detector, selected note range, source sound, and speaker bleed rather than changing Spectrum floor.

## References

- [AnalyserNode frequency data, MDN](https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode/getFloatFrequencyData).
- [Nyquist–Shannon sampling theorem](https://en.wikipedia.org/wiki/Nyquist%E2%80%93Shannon_sampling_theorem).
- [Harmonic-bin experiment](/blog/2026-11-04-spectrum-harmonic-bin-alignment-test/) — frequency resolution and display aggregation.
