---
title: "Vocal Range Map: SCORE, LIVE, RANGE, VOICE, Accuracy, and Coverage"
date: 15 May 2026
tags: ["Vocal Range Test"]
excerpt: "Compare actual browser maps from one downloadable WAV at four settings. See how Range gate and Low–High change accepted evidence, SCORE, RANGE, and relative Coverage without changing the audio."
modified: 2026-12-04
---

[Vocal Range Test](/vocal-range-test/) summarizes accepted detected pitches in a chromatic strip and four readouts. The reference is the nearest equal-tempered note, not the intended melody. **An accurately centered wrong note can look green and score highly.** This guide combines the readout and Accuracy/Coverage explanations so the definitions stay together.

## What enters the map

The map reads stored pitch history from the shared analyzer. Its live path uses waveform autocorrelation, not the Auto-Tune tool's YIN estimator. Frames must pass signal and sustained-voicing checks and map inside Low–High. Some short or weak events may fail those checks even if you hear them in the original recording.

Range Map **Sensitivity** changes the interpretation of existing history. It is stored separately from Pitch gate and does not change microphone gain or rewrite the captured audio. The heatmap, RANGE, and LIVE use different gates; a faint cell can appear without extending RANGE.

## SCORE: mean accepted-frame score

For each accepted frame, the detected frequency is compared with its nearest equal-tempered note in A4 = 440 Hz tuning. Absolute cents error is passed through the Accuracy scoring curve: it gives 100 up to 12 cents, then declines through the curve's breakpoints. SCORE averages the accepted frame scores, from 0 to 100.

SCORE is not the percentage of correct song notes. It does not add a bonus for range width, evaluate coverage as a separate achievement, or measure rhythm, breath support, or voice quality. Changing the accepted frames can change the mean. At the same intended A4 target, centered B4 can get full nearest-note credit. See the [target-versus-nearest-note example](/blog/2026-12-01-self-recording-singing-accuracy-research/).

## LIVE: current nearest-note reading

LIVE uses a more forgiving curve than SCORE and the Accuracy colors. During playback it follows the playhead; it does not rebuild the accumulated heatmap one frame at a time. High LIVE indicates proximity to a nearby tempered note, not identification of the intended note. Deliberate slides and vibrato need musical context; maximizing LIVE is not a universal goal.

## RANGE: filtered sustained span

RANGE shows the lowest and highest sustained notes that pass its stricter checks, including signal strength, continuous voicing, accumulated time, nearest-note score, and edge cleanup. It is not every transient frequency that entered the microphone. A forced note can still pass the gates: comfort is not measured.

Use your original recording and how the task felt to describe usable range. Tessitura cannot be derived by trimming a fixed number of notes from these endpoints, and a short map cannot measure endurance through a whole song. See [comfortable range mapping](/blog/2026-05-02-vocal-range/).

## VOICE: largest overlap with reference bands

VOICE compares RANGE with six fixed bands and selects the largest semitone overlap; ties follow the first matching entry in the list. It is a range-based hint, not a fach, gender, or choir-part assessment. A short exercise can produce a different label from a broader session without any classification change in your voice. See [voice types and the hint](/blog/2026-05-30-soprano-alto-tenor-bass-from-range-map/).

<p class="mb-blog-image"><img src="/blog/assets/vocal_range_test/vocal_range_test_indicators.png" alt="SCORE, LIVE, RANGE, and VOICE readouts"></p>
<p align="center"><em>Mean accepted-frame score, current nearest-note reading, filtered sustained span, and reference-band hint describe different aspects of the same session.</em></p>

## Accuracy controls hue; Coverage controls opacity

Accuracy uses the **25th-percentile frame score** in each semitone column, or the minimum when fewer than four frame scores are present. It does not use SCORE's mean. Color bands are green at 70+, yellow at 58–69, orange at 46–57, and red at 45 or lower. Those bands belong to this app's curve, not a validated grading standard.

Coverage is the column's accepted-frame count divided by the largest count in the current window. It controls opacity, approximately 0.22 to 0.94. It is relative dwell evidence, not volume, a number of separate attempts, or proof of habitual preference across your repertoire.

| Toggles | What remains visible |
|---|---|
| Accuracy + Coverage | Score hue with relative opacity |
| Accuracy only | Score hue with high fixed opacity |
| Coverage only | Neutral hue with relative opacity |
| Both off | Colored overlay hidden; available markers remain |

<p class="mb-blog-image"><img src="/blog/assets/vocal_range_test/vocal_range_heatmap.png" alt="Chromatic map with different hues and opacity"></p>
<p align="center"><em>Hue summarizes nearest-note scores; opacity reflects relative accepted-frame counts. Empty cells mean no qualifying data, not that you cannot sing those notes.</em></p>

## Four combinations, four observations

High coverage and favorable color mean many accepted frames and a favorable lower-quartile score in this exercise. Low coverage and favorable color mean fewer frames with that score; they do not establish latent potential. High coverage and red mean many accepted frames with a lower score, which deserves an audio/detector check. Low coverage and red provide limited evidence; they do not prove a difficult register caused avoidance.

<p class="mb-blog-image"><img src="/blog/assets/vocal_range_test/heatmap_problem_note.png" alt="Example map with one column colored differently from surrounding notes"></p>
<p align="center"><em>A contrasting column is a place to inspect the original and pitch trace. It does not prescribe repetitions or identify a physiological fault.</em></p>

## One input, four settings: actual browser results

Download [the single comparison WAV](/blog/assets/vocal_range_test/settings-comparison/same-input.wav) and import it once. It is a **generated tone sequence, not a singer**: C4 for 1.2 s, E4 +35 cents for 0.45 s, G4 for 3 s, and A4 +45 cents for 0.35 s, separated by short gaps. The final assigned tone does not produce a qualifying map column in these conditions; an audible event and accepted map evidence are different things.

<audio controls preload="none" aria-label="Single synthetic input reused across Range Map settings"><source src="/blog/assets/vocal_range_test/settings-comparison/same-input.wav" type="audio/wav"></audio>

Read the whole paused take, with Accuracy and Coverage on. Change **Range gate** (the Sensitivity control), then Low–High. Leave the recording untouched. These are actual Chromium/Linux observations from December 4, 2026:

| Range gate | Low–High | Displayed SCORE | Displayed RANGE | C4 Coverage | E4 Coverage | G4 Coverage |
|---|---|---|---|---|---|---|
| 0% | C3–C5 | 96 | E4–G4 | 39.2% | 15.0% | 100% |
| 50% | C3–C5 | 96 | C4–G4 | 40.2% | 15.6% | 100% |
| 100% | C3–C5 | 96 | C4–G4 | 40.2% | 15.6% | 100% |
| 50% | C4–F4 | 90 | C4–E4 | 100% | 38.8% | Outside window |

The Coverage percentages are **relative counts used to paint opacity**, not additional numeric readouts in the UI and not percentages of the exercise completed. We observed the app's original canvas alpha values and converted them using its `alpha = 0.22 + 0.72 × relative count` rule. The current Rust calculation independently matched the displayed SCORE, RANGE, and relative Coverage for each condition.

<p class="mb-blog-image"><img src="/blog/assets/vocal_range_test/settings-comparison/gate-0-wide-browser.png" alt="Actual same-input browser map at Range gate zero with SCORE 96 and RANGE E4 to G4"></p>
<p align="center"><em>At 0%, C4 paints a cell but does not extend the stricter sustained RANGE. A cell and a range endpoint use different acceptance checks.</em></p>

<p class="mb-blog-image"><img src="/blog/assets/vocal_range_test/settings-comparison/gate-50-narrow-browser.png" alt="Actual same-input browser map narrowed to C4 through F4 with SCORE 90 and RANGE C4 to E4"></p>
<p align="center"><em>The same retained audio, Range gate 50%, Low C4–High F4. Excluding G4 changes the average and the Coverage denominator; it adds no singing time to C4.</em></p>

The first three rows round to the same SCORE even though acceptance and RANGE change. Raising a setting does not guarantee a visible score change. Narrowing the window removes the long, centered G4 segment from the average and makes C4 the busiest remaining column. Its Coverage rises to 100% because the denominator changed, not because anyone practiced it more. VOICE also changed from Baritone to Bass in the narrow view through the overlap rule; no person's voice was classified.

[Browser observations and original canvas ratios](/blog/assets/vocal_range_test/settings-comparison/browser-results.json), [input event times and SHA-256](/blog/assets/vocal_range_test/settings-comparison/inputs.json), [native calculation provenance](/blog/assets/vocal_range_test/settings-comparison/native-provenance.json), and [the narrow-condition frame counts](/blog/assets/vocal_range_test/settings-comparison/gate-50-narrow-native.csv) document the conditions. These results apply to this input and these settings. Use your original audio to check a change before interpreting it as a change in your singing.

## Keep conditions beside the numbers

Choose one short reference task and record the key, intended notes, Low–High, Pitch gate, Range Map Sensitivity, microphone position, and register used. If you compare another take, keep these conditions similar and listen to the original. A color or SCORE change supports only a change in accepted nearest-note evidence under those settings.

Takes may restore from local browser caching after refresh, so refresh does not necessarily leave an empty session. Download important audio; log observations separately if you need a long-term record. These calculations do not establish that repeated mapping improves singing or that a particular note requires 10–20 repetitions.

## References

- [Intonation](https://en.wikipedia.org/wiki/Intonation_(music)) and [Tessitura](https://en.wikipedia.org/wiki/Tessitura) — terminology.
- [Research and reference-note calculations](/blog/2026-12-01-self-recording-singing-accuracy-research/) — comparison limits.
- Calculation basis checked against `src/tools/range_gauge.rs` and the shared analyzer on December 4, 2026; the curve and gates are implementation choices, not clinical or educational validation.
