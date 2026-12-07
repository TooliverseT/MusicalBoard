---
title: "Reading a Vocal Spectrum: Harmonics, Microphone Effects, and Limits"
date: 09 May 2026
tags: ["Vocal Spectrum"]
excerpt: "Read a vocal frequency graph without confusing its strongest peak with pitch or its shape with vocal health. Compare harmonics, vowels, and microphone conditions, and understand the limits of the spectrum readouts."
modified: 2026-12-04
---

A vocal spectrum shows how recorded signal energy is distributed over frequency. It can help you compare two sounds under similar conditions. **It cannot establish healthy technique, breath support, voice type, or the cause of a register transition.** [Vocal Spectrum](/audio-spectrum-analyzer/) analyzes microphone input or a loaded take locally in your browser. This guide explains what its graph can support and what still requires listening or individual assessment.

## Fundamental frequency and harmonics

A periodic voiced sound has a fundamental frequency, F0, and harmonics near integer multiples of it. For an F0 of 131 Hz, those multiples are near 262, 393, and 524 Hz. Unvoiced consonants and background noise need not form that pattern.

The fundamental need not be the strongest component. Vowels, vocal-tract resonances, the source signal, room sound, and microphone response all affect the recorded heights. A strong second or third harmonic is not evidence of poor support. Our [harmonic-bin experiment](/blog/2026-11-04-spectrum-harmonic-bin-alignment-test/) uses known synthetic harmonics to demonstrate how PEAK can move while the assigned F0 stays fixed.

<p class="mb-blog-image">
  <img src="/blog/assets/vocal_spectrum/vocal_spectrum.png" alt="Vocal spectrum showing frequency components as bars on a logarithmic axis">
</p>
<p align="center"><em>Bars represent frequency components of the recorded signal. Their relative heights vary; the tallest bar need not be the fundamental.</em></p>

FFT separates a short analysis window into frequency bins. Harmonics do not always fall exactly at bin centers, so a component can spread across adjacent bins. The graph's logarithmic axis also makes equal frequency differences occupy unequal horizontal distances. Irregular-looking spacing or shifting heights therefore cannot diagnose a technique problem.

## Frequency and dBFS axes

The horizontal axis is logarithmic: 100 to 200 Hz and 1,000 to 2,000 Hz each span an octave. The default selected range is 80 Hz to 16 kHz, subject to the available signal bandwidth. Min–Max lets you focus the display on another band.

The vertical scale is displayed in dBFS, relative to digital full scale. Negative values indicate lower digital magnitudes. This is not a calibrated sound-pressure measurement, and no single bar height defines a healthy voice. Moving closer to the microphone or changing input gain can alter levels without indicating a change in singing ability.

Spectrum floor controls which weak components remain visible and enter the statistics. A higher percentage lowers the cutoff, including weaker signal **and noise**; it does not improve the recording or separate voice from background sound. Keep it fixed when comparing takes.

## Formants describe resonances, not a technique score

Formants are vocal-tract resonances that shape the harmonic envelope. Changing a vowel can strengthen different harmonics even at the same pitch. A formant is not simply whichever individual FFT bar is tallest.

The [Stanford CCRMA singing-acoustics material](https://ccrma.stanford.edu/CCRMA/Courses/152/singing.html) discusses the singer's formant cluster, often around 2.5–3 kHz, in the context of trained singing and voice production. It is especially associated with certain classical singing practices; it is not a feature required of every singer, genre, pitch, or vowel. A visible peak in that band does not prove that you produced that cluster or identify your laryngeal position.

Use vowel changes to explore recorded spectral differences if comfortable. Do not try to raise a particular bar by lowering your larynx or changing your throat based on this display. These sources explain acoustics; they do not validate a MusicalBoard exercise for improving resonance or vocal health.

## Register changes and consonants: compare before interpreting

A register change can coincide with a change in spectral balance, but so can vowel, loudness, microphone distance, room reflection, and detection settings. If a pattern changes at a particular note, note the moment and listen again. The graph cannot identify a passaggio or explain why a transition feels difficult. A smooth pattern does not establish a smooth or healthy transition.

Sibilant consonants such as “s” and “sh” often add high-frequency energy over a broad band. The exact band depends on the consonant, speaker, and recording chain; a fixed 5 kHz boundary is not a diagnostic rule. A high-frequency spike may also come from background noise or another source.

If the recording sounds harsh, compare the same phrase with a small change in microphone angle or distance, keeping gain and display settings fixed. Listen to the originals and compare a silence segment. Lower bars alone do not establish better articulation: moving the microphone can lower voice and noise together.

## What PEAK, LEVEL, CENTROID, and RMS mean here

- **PEAK** is the frequency label of the strongest eligible FFT bin in the selected band. It may identify a harmonic or noise rather than F0.
- **LEVEL** is that bin's displayed dBFS level, not total loudness or calibrated SPL.
- **CENTROID** is a magnitude-weighted frequency average of retained bins. It can describe a spectral shift under fixed settings; it does not rate voice quality.
- **RMS** is the root mean square of retained FFT magnitudes inside Min–Max and above Spectrum floor, converted to dB. It is not waveform RMS, SPL, or LUFS.

Changing the range or floor changes the set of eligible bins and can change the numbers even for identical input. The [floor experiment](/blog/2026-11-27-spectrum-floor-rms-centroid-test/) reproduces that calculation. Bar, Line, and Circle are display choices over the same spectrum; they do not add independent measurements.

## A controlled comparison you can make

This workflow is an editorial suggestion for inspecting a recording, not an established vocal-training method.

1. Select an easy note and one vowel. Record a short original in empty Take A using [Singing Recorder](/singing-recorder/).
2. Keep microphone position, input gain, and pitch similar. Record Take B with one change, such as another vowel.
3. Keep Min–Max and Spectrum floor the same. On playback, place each take at the corresponding held segment; slots do not automatically align the same phrase.
4. Listen first, then compare the distribution of components and the readouts. Write what changed in the recording, without assigning a health or technique verdict.

Playback analysis follows the active take's timeline. If a pitch trace looks unusual too, inspect the original audio and check detection settings. Two displays changing together do not establish the root cause. Synthetic tests illustrate the analysis pipeline's behavior; they are not diagnoses of real voices.

## Choose the guide for your question

- [PEAK, LEVEL, CENTROID, and RMS](/blog/2026-05-18-spectrum-peak-level-centroid-rms/) explains the calculations and peak-hold behavior.
- [Bar, Line, and Circle](/blog/2026-05-22-spectrum-bar-line-circle-view/) explains display choices.
- [Frequency Range and Sensitivity](/blog/2026-05-23-spectrum-frequency-range-sensitivity/) explains which components are included.

Use the spectrum to describe the recorded signal under known settings, then use listening and the musical context to interpret that observation. Persistent vocal difficulties need an individual assessment; a spectral shape cannot resolve them.

## References

- [Singing Voice Acoustics, Stanford CCRMA](https://ccrma.stanford.edu/CCRMA/Courses/152/singing.html) — acoustic background, not a browser-based technique assessment.
- [Web Audio API, MDN](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API) — browser audio processing.
- [MusicalBoard harmonic-bin experiment](/blog/2026-11-04-spectrum-harmonic-bin-alignment-test/) and [floor/statistics experiment](/blog/2026-11-27-spectrum-floor-rms-centroid-test/) — reproducible synthetic calculations, with their limits documented.
