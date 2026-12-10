---
title: "Why a Pitch Graph Misses Short Notes or Jumps During a Slide"
date: 10 December 2026
tags: ["Vocal Pitch Monitor"]
excerpt: "Five downloadable WAVs show what a pitch graph displays on short notes, a sudden note change, and two slides. Compare the dots with the known timing before judging your onset or pitch."
---

**A short note can disappear from a pitch graph, and a dot during a slide can look early.** Five test files let you compare what you hear with what the graph draws.

We imported the files into [Vocal Pitch Monitor](/vocal-pitch-monitor/), which plots estimated pitch over time. At Pitch gate 50%, a 10 ms A3 produced no main dot, a clean A3-to-E4 jump briefly showed A2, and the dots on a fast slide lined up much more closely with the pitch halfway through each analysis window than with the pitch at the plotted time.

## What time does a pitch dot represent?

For these 44.1 kHz imports, the monitor analyzes **2,048 samples at a time (46.44 ms)** and starts a new window every **1,103 samples (25.01 ms)**. Adjacent windows overlap. The graph timestamps each estimate at the **start** of its window. A dot at 1.000 s can therefore use audio through about 1.046 s. A dot just before a note begins can contain samples of that note.

We used clean mono, 16-bit PCM WAVs with a nominal peak of 0.08 (about −22 dBFS). The two short-note files play seven bursts of A3 (220 Hz) with 3 ms fades at each end. The other three start on A3 and change to E4 (329.63 Hz) at 1.250 s, either instantly or over 100 or 500 ms. The slide rises at a constant rate in cents, and oscillator phase carries through each change. The [reference timeline](/blog/assets/vocal_pitch_monitor/pitch-timing/truth-timeline.csv) gives the exact sample positions and pitches.

All results below use **Pitch gate 50%, Low A0, High C8, Other pitches on, Highlight off** unless specified. Purple dots indicate the selected main pitch. Small gray dots can show other stored candidates. We count a dot as near the reference if its frequency is **within 50 cents** (half a semitone), an evaluation rule for this experiment.

## How short can a note be before its dots disappear?

In one file each note starts on the analysis grid. In the second file the same bursts start about 12.5 ms later, roughly half the distance between windows. The table counts windows that overlap any part of the note, including the fades. Each cell gives **A3 dots within 50 cents / overlapping windows**. At 50%, the remaining windows in these two files drew no main dot.

| A3 duration | On the frame grid | 12.5 ms later |
|---|---:|---:|
| 10 ms | 0 / 2 | 0 / 2 |
| 20 ms | 2 / 2 | 1 / 3 |
| 30 ms | 2 / 3 | 2 / 3 |
| 45 ms | 3 / 3 | 2 / 4 |
| 60 ms | 3 / 4 | 3 / 4 |
| 90 ms | 5 / 5 | 4 / 6 |
| 160 ms | 7 / 8 | 7 / 8 |

The 20 ms example shows why a duration by itself gives an incomplete picture. Both files contain the same burst, but shifting it changes how much of it falls inside each analysis window. The second file had more overlapping windows and fewer main dots near A3. In the first file, one dot appears 25 ms before the start of the burst because that window extends about 21 ms past the onset.

At Pitch gate 100%, the 10 ms burst displayed two main dots at each alignment. All four were outside the 50-cent interval, around 228.5–229.7 Hz. With uploaded files, the slider changes which stored candidates qualify for display. The original 46 ms analysis windows stay in place. [Pitch gate and uploaded files](/blog/2026-10-20-upload-pitch-gate-reanalysis-test/)

<!-- 각 길이의 실제 발음 구간과, 시작 시점을 바꿨을 때 A3가 표시된 창의 시작 위치를 비교하는 그림. -->
<p class="mb-blog-image">
  <img src="/blog/assets/vocal_pitch_monitor/pitch-timing/short-note-timing.png" alt="Two grids compare where A3 dots appear relative to the onset and duration of seven short notes, on the analysis grid and with a 12.5 millisecond shift">
</p>
<p align="center"><em>The green bars show when each burst is in the file. Purple dots use the analysis window’s start time, so some appear to the left of the bar.</em></p>

## Can a clean note change produce an octave-low dot?

At 1.250 s the step file jumps from A3 straight to E4. The window beginning **24.44 ms before the jump** includes about 24 ms of A3 and 22 ms of E4. It selected **110.25 Hz**, close to A2, at both gate settings. The windows immediately either side give the following readings.

| Window start relative to the jump | Audio in window | Main pitch at 50% |
|---|---|---:|
| −49.46 ms | A3 | 220.50 Hz |
| −24.44 ms | A3 and E4 | 110.25 Hz |
| +0.57 ms | E4 | 329.10 Hz |
| +25.58 ms | E4 | 329.10 Hz |

The detector uses autocorrelation, which compares the waveform with time-shifted copies to look for repetition. Two cycles of A3 and three cycles of E4 each take about 9.1 ms. That makes a candidate near 110 Hz plausible when both pitches share a window. The input timeline contains just the A3 and E4 holds. [Cross-correlation definition](https://numpy.org/doc/stable/reference/generated/numpy.correlate.html)

<!-- 실제 브라우저에서 계단 전환 직전에 A2 부근의 보라색 점이 보이는 화면. -->
<p class="mb-blog-image">
  <img src="/blog/assets/vocal_pitch_monitor/pitch-timing/pitch-step-browser.png" alt="Vocal Pitch Monitor browser capture showing an isolated purple dot near A2 between the A3 and E4 traces after importing the step WAV">
</p>
<p align="center"><em>The actual browser import at 50%. The low dot carries the start time of the window that spans the jump.</em></p>

## Why can a fast slide look ahead of the audio?

We compared each selected pitch with two points on the reference slide: the start of its window, where the graph draws the dot, and the midpoint 23.22 ms later. We used only windows fully inside the slide. Every such window had a main dot at both 50% and 100%. The median absolute error shows how far those dots were from the known pitch at each of the two times.

| Slide duration | Windows | Within 50 cents at start | Within 50 cents at midpoint | Median error at start / midpoint |
|---|---:|---:|---:|---:|
| 100 ms | 3 | 0 / 3 | 3 / 3 | 171.1 / 8.5 cents |
| 500 ms | 19 | 19 / 19 | 19 / 19 | 35.9 / 3.4 cents |

In the 100 ms file, the reference pitch rises about **163 cents** between the start and midpoint of a window. In the 500 ms file it rises about **33 cents** over the same time. The same timestamp choice makes a much bigger visual difference on the fast slide. The midpoint was a closer comparison for these two synthetic sweeps. The step example shows how a window spanning a sudden change can instead yield a pitch far from either of its notes.

<!-- 변화점 기준 시각에 맞춰 계단 전환, 100 ms 슬라이드, 500 ms 슬라이드의 정답과 실제 점을 겹친 그림. -->
<p class="mb-blog-image">
  <img src="/blog/assets/vocal_pitch_monitor/pitch-timing/transition-timing.png" alt="Three pitch timelines compare the known A3 to E4 step and slides with measured dots, showing an octave-low step dot and a larger timing offset on the faster slide">
</p>
<p align="center"><em>The green line is the pitch written into the WAV. Purple dots use the window-start times and exact frequencies from the native run, checked against the browser trace. The step panel extends down to show the A2 dot.</em></p>

## Listen, download, and repeat

Start with a low playback volume. The short-note files contain isolated sine tones separated by silence.

<p><strong>Short A3 notes, on the frame grid</strong></p>
<audio controls preload="metadata" src="/blog/assets/vocal_pitch_monitor/pitch-timing/short-notes-aligned.wav"></audio>
<p><strong>A3 to E4, instant step</strong></p>
<audio controls preload="metadata" src="/blog/assets/vocal_pitch_monitor/pitch-timing/pitch-step.wav"></audio>
<p><strong>A3 to E4, 100 ms slide</strong></p>
<audio controls preload="metadata" src="/blog/assets/vocal_pitch_monitor/pitch-timing/slide-100ms.wav"></audio>

| Fixture | Download |
|---|---|
| A3 notes from 10 to 160 ms, on the frame grid | [WAV](/blog/assets/vocal_pitch_monitor/pitch-timing/short-notes-aligned.wav) |
| Same short notes shifted by 12.5 ms | [WAV](/blog/assets/vocal_pitch_monitor/pitch-timing/short-notes-offset.wav) |
| A3 to E4 step | [WAV](/blog/assets/vocal_pitch_monitor/pitch-timing/pitch-step.wav) |
| A3 to E4 slide over 100 ms | [WAV](/blog/assets/vocal_pitch_monitor/pitch-timing/slide-100ms.wav) |
| A3 to E4 slide over 500 ms | [WAV](/blog/assets/vocal_pitch_monitor/pitch-timing/slide-500ms.wav) |

Import the two short-note files into [Vocal Pitch Monitor](/vocal-pitch-monitor/) with the same settings. Compare the first two bursts at 50% and again at 100%. Then import the step and either slide. When you listen back to a quick ornament in your own recording, compare the notes on both sides of the change before judging the ornament from a single dot.

For the exact frequencies, use the [frame CSV](/blog/assets/vocal_pitch_monitor/pitch-timing/native-frames.csv) and [summary JSON](/blog/assets/vocal_pitch_monitor/pitch-timing/native-summary.json). They come from the app’s Rust detector and display selection compiled natively. We then uploaded all five WAVs into the local release app in Chromium and checked every main dot’s count and position at both gate settings. The [browser evidence](/blog/assets/vocal_pitch_monitor/pitch-timing/browser-results.json) records the actual canvas coordinates alongside the corresponding native values.

The [input manifest](/blog/assets/vocal_pitch_monitor/pitch-timing/inputs.json) includes the WAV hashes and reference segments. To reproduce one file’s analysis, save the [standalone Rust runner](/blog/assets/vocal_pitch_monitor/pitch-timing/detector-reproduction.rs) beside the WAV and run the following commands. The runner expects the header and sample format used by the supplied files.

```sh
rustc --edition=2021 -O -A warnings detector-reproduction.rs -o pitch-timing
./pitch-timing pitch-step.wav
```

To regenerate the WAVs, reference timeline, summaries, and plots, run `python3 scripts/make_pitch_timing_fixtures.py` from a checkout with NumPy, Matplotlib, and rustc. The [generator source](/blog/assets/vocal_pitch_monitor/pitch-timing/make_pitch_timing_fixtures.py) uses the detector from that checkout. The browser check runs separately with `python3 scripts/verify_pitch_timing.py` against the local release app.

These times apply to uploaded synthetic tones at the verified decode rate. A real onset can contain breath, consonants, or harmonics, and browsers can resample an upload to the AudioContext rate. If a quiet sustained note also drops out, compare against the [quiet-input level ladder](/blog/2026-10-28-quiet-pitch-detection-level-ladder-test/). [Browser audio decoding and sample rate](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData)
