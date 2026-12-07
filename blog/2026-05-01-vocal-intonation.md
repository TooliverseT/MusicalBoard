---
title: "Vocal Intonation: Compare Your Singing with the Intended Note"
date: 01 May 2026
tags: ["Vocal Pitch Monitor"]
excerpt: "Listen to retained A4, wrong-note B4, and flat-A4 WAVs with actual browser scores. Separate the intended target from detected note names and nearest-note SCORE before interpreting your singing."
modified: 2026-12-04
---

**Intonation asks whether you sang the notes you intended.** A pitch detector estimates a frequency; it does not know your melody. A steady B4 can look well centered while being the wrong note for a phrase that calls for A4. This guide shows how to keep the reference, detected note, and recording together when you inspect your singing with [Vocal Pitch Monitor](/vocal-pitch-monitor/).

## Pitch, intonation, and the reference

Pitch describes the perceived highness or lowness of a sound. For a periodic tone, the fundamental frequency is an important physical correlate: A4 is 440 Hz in the tuning used by MusicalBoard. Intonation concerns pitch accuracy in context, including the relationship between notes. A deliberate slide or vibrato needs that musical context too; a perfectly horizontal trace is not the goal for every phrase.

For a known target frequency, signed error in cents is `1200 × log₂(detected frequency / target frequency)`. Positive means above that reference; negative means below it. With A4 as the target, B4 is +200 cents even though B4 is itself an equal-tempered note. The [research and calculation review](/blog/2026-12-01-self-recording-singing-accuracy-research/) includes a reproducible example of this distinction.

MusicalBoard's cents readout uses the **nearest equal-tempered note**, not a target supplied by your score. Vocal Range Test SCORE summarizes accepted frames' proximity to nearby tempered notes; it does not recognize the intended melody. A high SCORE cannot establish that a passage was sung correctly. Keep the target note names beside any numbers you compare.

## Listen to a wrong note that still scores 100

These three files are generated single tones, **not recordings of a singer**. Each lasts 3.5 seconds, with a three-second tone and short silence at both ends. The assigned target is A4 for all three files. The examples extend the assigned-frequency calculations with retained audio and actual browser imports.

| Input | Assigned error from target A4 | Browser RANGE | Browser SCORE |
|---|---|---|---|
| A4 reference, 440 Hz | 0 cents | A4–A4 | 100 |
| B4 comparison, about 493.88 Hz | +200 cents | B4–B4 | 100 |
| A4 comparison, 30 cents flat | −30 cents | A4–A4 | 72 |

**A4 reference:**
<audio controls preload="none" aria-label="Generated A4 target reference"><source src="/blog/assets/vocal_pitch_monitor/target-note-comparison/target-a4.wav" type="audio/wav"></audio>

[Download A4 WAV](/blog/assets/vocal_pitch_monitor/target-note-comparison/target-a4.wav).

**B4, the wrong target note:**
<audio controls preload="none" aria-label="Generated B4 wrong-note comparison"><source src="/blog/assets/vocal_pitch_monitor/target-note-comparison/wrong-b4.wav" type="audio/wav"></audio>

[Download B4 WAV](/blog/assets/vocal_pitch_monitor/target-note-comparison/wrong-b4.wav).

**A4, 30 cents flat:**
<audio controls preload="none" aria-label="Generated A4 thirty cents flat"><source src="/blog/assets/vocal_pitch_monitor/target-note-comparison/flat-a4.wav" type="audio/wav"></audio>

[Download flat A4 WAV](/blog/assets/vocal_pitch_monitor/target-note-comparison/flat-a4.wav).

Listen to the reference and B4 in turn. B4 is a different note, although the browser gives it the same SCORE as A4. The flat A4 stays in A4's nearest-note column while receiving a lower score. The **target error** column describes the assigned source frequencies; the **RANGE and SCORE** columns are observed app outputs. Neither column reports a human performance.

<p class="mb-blog-image"><img src="/blog/assets/vocal_pitch_monitor/target-note-comparison/wrong-b4-browser.png" alt="Actual browser import of the generated B4 file showing SCORE 100 and RANGE B4 to B4"></p>
<p align="center"><em>Chromium/Linux, December 4, 2026: imported B4, Range gate 50%, Low C3–High C6, Accuracy and Coverage on. A4 was our external target; the app was not supplied a melody to grade.</em></p>

To reproduce, import each WAV into [Singing Recorder](/singing-recorder/) and open [Vocal Range Test](/vocal-range-test/) in the same tab. Use the settings in the caption and read the whole paused take. The browser decoded these mono PCM16 files at 44.1 kHz. Current Rust calculations reproduced the displayed scores and ranges; the flat comparison's unrounded native mean was about 72.21, displayed as 72.

[Browser observations](/blog/assets/vocal_pitch_monitor/target-note-comparison/browser-results.json), [assigned inputs and file hashes](/blog/assets/vocal_pitch_monitor/target-note-comparison/inputs.json), and [detected candidates for B4](/blog/assets/vocal_pitch_monitor/target-note-comparison/wrong-b4-frames.csv) retain the evidence. These easy single tones demonstrate the metric's reference, not its accuracy on every voice. Use the intended note name beside the graph when checking your own phrase.

## First check what the trace represents

Allow microphone access and sing one comfortable note. The monitor plots estimated note height against time. Use a single voice, preferably with headphones if a reference or backing track is playing. Speaker sound and accompaniment can influence detection.

<p class="mb-blog-image">
  <img src="/blog/assets/vocal_pitch_monitor/pitch_monitor.png" alt="Vocal Pitch Monitor showing detected note height over time">
</p>
<p align="center"><em>The trace shows detected pitch. Compare its note height with a reference you have chosen; the graph does not identify your intended melody.</em></p>

If the line disappears, check microphone permission, level, Low–High, and Pitch gate before deciding you sang poorly. If it jumps an octave, listen to the original and try a simpler single note. An octave jump can be a detection error: our [220/440 Hz experiment](/blog/2026-11-11-pitch-detection-octave-error-220-440/) demonstrates that possibility with synthetic inputs. A graph alone cannot diagnose breath support, vocal-fold control, or tension.

Your live voice and a recording can sound different because of bone conduction and the microphone's response. That difference in timbre does not prove why a note is flat. Check an audible reference rather than assuming that the recording is a complete representation of what every listener hears.

## A reference-and-retry workflow

This is a suggested way to inspect a short attempt, not a training intervention tested on MusicalBoard.

1. **Choose the note.** Play a comfortable key in [Virtual Piano](/virtual-piano/) and write down its name. The piano uses a finite, decaying sample. Sustain lets it finish after release; replay it when it fades. It is not a continuous drone.
2. **Sing a short attempt.** Match the reference with an easy vowel or hum. Check the detected note name as well as its cents. Do not chase a number by pushing your voice higher or louder.
3. **Record the original.** In [Singing Recorder](/singing-recorder/), select empty Take A. Listen for one question, such as whether the final part of a held A4 falls below its start. Review the same moment on the trace.
4. **Change one thing in Take B.** Replay the reference or slow a two-note interval. Keep microphone distance, vowel, key, and analysis settings similar. Set each take's playhead to the corresponding phrase before comparing; slots do not automatically align phrases.
5. **Retry without watching.** Use empty Take C, then check the original playback and target again. This helps you ask whether the immediate retry is repeatable; it does not establish long-term improvement.

Download recordings you want to retain. Take storage is local browser storage with retention limits, not a permanent archive. Use uncorrected recordings for this comparison: Auto-Tuned audio describes processing, not a change in your unprocessed singing.

## Add scales when the question involves movement

[Vocal Scales](/vocal-scales/) plays sampled piano patterns at the selected key and tempo. Choose a short pattern and use its audible notes as your references. The pitch trace remains an estimate of your input; do not assume it automatically grades each scale note.

<p class="mb-blog-image">
  <img src="/blog/assets/vocal_pitch_monitor/scales_and_monitor.png" alt="Vocal Scales and Vocal Pitch Monitor open together on the dashboard">
</p>
<p align="center"><em>Use the accompaniment to establish the reference sequence, then compare detected note names and original playback with that sequence.</em></p>

If an interval is unclear, slow it down and compare its two endpoints separately. Select a tempo at which you can listen and respond comfortably; no fixed tempo or repetition count is required. An interval exercise answers a different question from a held note: did you move by the intended distance, rather than merely center each endpoint near some piano key?

## What the evidence supports about feedback and warm-up

Blanco, Tassani, and Ramirez's [2021 pitch-matching study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8297736/) found benefits from target-aware visual feedback in a specific novice single-note task. Its transfer phase used the same five targets in a different order. It did not test MusicalBoard, daily recording, new songs, or long-term retention. A generic moving trace is also different from that study's explicit target display.

Recording provides material to review, but repeated playback alone has not been established by the studies reviewed here as a universal way to improve singing. The [three-study review](/blog/2026-12-01-self-recording-singing-accuracy-research/) distinguishes self-evaluation from an improvement intervention.

If gentle humming or another familiar warm-up is part of your routine, keep it comfortable. We do not prescribe a 5–7 minute sequence or claim that it makes the graph more stable: the sources here do not establish that effect or dose. Likewise, there is no evidence here that three 20-minute sessions outperform an hour for most singers. Choose manageable attempts, rest when needed, and stop if singing causes discomfort. Persistent difficulties deserve individual advice rather than diagnosis from the graph.

## Leave a specific observation for the next attempt

A useful note is “The target was A4; Take B held its ending closer to that reference than A, but C drifted again.” That is an example of a comparison record, not a reported result. Note names, original audio, and comparable settings make that statement interpretable. A higher session SCORE alone does not.

## References

- [Intonation (music), Wikipedia](https://en.wikipedia.org/wiki/Intonation_(music)) — terminology, not evidence of a practice effect.
- [Blanco, Tassani, and Ramirez (2021), Effects of Visual and Auditory Feedback in Violin and Singing Voice Pitch Matching Tasks](https://pmc.ncbi.nlm.nih.gov/articles/PMC8297736/) — short target-matching experiment, with the limits described above.
- [Does Self-Recording Improve Singing Accuracy?](/blog/2026-12-01-self-recording-singing-accuracy-research/) — source access notes and the target-versus-nearest-note calculation.
