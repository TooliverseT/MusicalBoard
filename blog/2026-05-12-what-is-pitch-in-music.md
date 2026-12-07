---
title: "Pitch, Frequency, and Intervals: Read Note Names in Equal Temperament"
date: 12 May 2026
tags: ["Vocal Pitch Monitor"]
excerpt: "Convert MIDI notes to Hz, distinguish pitch from spectrum and interval, and understand why nearest-note cents cannot establish that a sung melody matched its target."
modified: 2026-12-04
---

Pitch is the perceived highness or lowness of a sound. Frequency is a physical repetition rate in Hz. For a periodic musical tone, fundamental frequency is an important correlate of pitch; complex and noisy sounds do not reduce to a guarantee that the tallest frequency peak is the perceived note.

## The tuning used by the display

MusicalBoard uses A4 = 440 Hz and twelve-tone equal temperament for note labels. Equal temperament divides the octave's 2:1 frequency ratio into twelve equal ratios, each `2^(1/12)`. A semitone is 100 cents; an octave is 1,200 cents. Other tuning references and systems exist, so 440 Hz is not a universal requirement for musical accuracy.

For MIDI note number `m`, frequency is `440 × 2^((m − 69)/12)`. Conversely, the continuous MIDI value is `69 + 12 × log₂(frequency/440)`. Rounding it selects the nearest tempered note.

| Note | MIDI | Frequency in this tuning |
|---|---:|---:|
| A3 | 57 | 220 Hz |
| C4 | 60 | About 261.626 Hz |
| A4 | 69 | 440 Hz |
| C5 | 72 | About 523.251 Hz |
| A5 | 81 | 880 Hz |

<p class="mb-blog-image"><img src="/blog/assets/vocal_pitch_monitor/piano_note_frequency.png" alt="Piano note names and corresponding frequencies"></p>
<p align="center"><em>Frequencies depend on the tuning reference. In A4 = 440 Hz equal temperament, an octave doubles frequency.</em></p>

## Pitch, interval, and spectrum

A pitch names one location; an interval relates two. C4 to E4 is a major third, four semitones in equal temperament. C4 to G4 is a perfect fifth, seven semitones. Two steady notes can still form the wrong interval for a melody.

The spectrum describes components of the recorded sound. Harmonics can extend well above the fundamental into several kHz. A general hearing range often quoted as approximately 20 Hz–20 kHz is not a measurement of a particular listener, and it is different from the range of fundamentals a singer uses. See [reading a spectrum](/blog/2026-05-09-vocal-spectrum/) for why PEAK need not be F0.

Close-frequency components can create beating; in a simple two-tone example the beat rate is their frequency difference. Ensemble tuning involves the musical relationship and tuning system too. Equal-tempered chords do not make every harmonic align exactly. A flat offset does not universally mean sadness, and a sharp offset does not universally mean brightness.

## Read the trace against a target

[Vocal Pitch Monitor](/vocal-pitch-monitor/) estimates pitch over time on a logarithmic note axis. Low–High sets the displayed note window and helps select the main stored candidate. Pitch gate filters detection/display; it does not remove noise from the recorded file. “Other pitches” displays additional candidates, not a direct measurement of independent singers or harmonics.

<p class="mb-blog-image"><img src="/blog/assets/vocal_pitch_monitor/pitch_monitor.png" alt="Estimated pitch shown over time in Vocal Pitch Monitor"></p>
<p align="center"><em>Compare detected note names with the intended reference. A stable trace alone does not establish correct melody or healthy technique.</em></p>

The cents readout compares the detected frequency to the nearest tempered note. With A4 as the intended target, a steady B4 can show zero nearest-note cents while being +200 cents above the target. The [intonation guide](/blog/2026-05-01-vocal-intonation/) explains a reference-based comparison and the limits of SCORE.

For vibrato, define whether width means one-sided amplitude or peak-to-peak extent. There is no universal “good” width of ±0.5 semitones. Use [rate and extent](/blog/2026-05-03-vibrato/) to describe movement in context. Neither a flat high note nor a wavy trace identifies its physiological cause.

## Try the conversion before evaluating a voice

Play A4 and A5 in [Virtual Piano](/virtual-piano/), then compare their labels and octave positions. Its sampled notes decay; replay when needed. If you record a comfortable short hold, check the original playback and note name before interpreting cents. This is a way to inspect a reference task, not a proven training program.

## References

- [Pitch (music)](https://en.wikipedia.org/wiki/Pitch_(music)) — perception and physical correlates.
- [Equal temperament](https://en.wikipedia.org/wiki/Equal_temperament) — tuning ratios.
- [MIDI tuning standard](https://en.wikipedia.org/wiki/MIDI_tuning_standard) — note/frequency conventions.
- [Scientific pitch notation](https://en.wikipedia.org/wiki/Scientific_pitch_notation) — octave labels.
