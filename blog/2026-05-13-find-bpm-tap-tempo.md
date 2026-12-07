---
title: "Find a Song’s Tempo with Tap: Four Intervals, Pulse Choice, and Verification"
date: 13 May 2026
tags: ["Online Metronome"]
excerpt: "Calculate tempo from the latest four tap intervals, check half- and double-time readings, and distinguish pulse measurement from meter detection."
modified: 2026-12-04
---

Tap tempo measures the interval between **your taps**. It does not analyze an uploaded song or identify its meter. In [Online Metronome](/online-metronome/), tap the BPM display on consecutive pulses, then compare the click with the recording over several bars.

## What the calculation uses

The app keeps the latest five timestamps, which provide at most four intervals. It rounds `60,000 / mean interval in milliseconds` to an integer BPM. A gap **greater than 3,000 ms** clears the old tap history. Results outside 30–300 BPM are not applied.

| Latest intervals | Mean | Calculation | Display |
|---|---|---|---|
| 500, 500, 500, 500 ms | 500 ms | 60,000 / 500 | 120 BPM |
| 750, 745, 748, 752 ms | 748.75 ms | about 80.13 | 80 BPM |

These are arithmetic examples, not measurements of a song or a user. Continuing for more than five taps lets earlier errors leave the buffer; it does **not** average the whole run or guarantee increasing accuracy.

<p class="mb-blog-image"><img src="/blog/assets/metronome/tap_tempo_diagram.png" alt="Tap interval and BPM formula illustration"></p>
<p align="center"><em>Five timestamps provide four intervals. A longer run still uses only the latest four.</em></p>

## Choose what each tap represents

Listen to the accompaniment and decide which pulse you are following. A melody can contain offbeats or delayed entries. Counting four over a recording does not prove 4/4; check accents, phrase structure, or the score. Tap cannot distinguish 3/4 from 6/8.

In a quarter-note 120 BPM song, tapping every second quarter reads about 60; tapping eighth notes reads about 240. Neither is necessarily a tap-timing error, but the unit must be named. In 4/4, tapping only the downbeat measures bars per minute: 120 quarter-note BPM becomes 30 taps per minute.

The app uses the time signature's numerator as click slots per bar. With 6/8, Off produces six eighth-note slots. If the score specifies dotted-quarter = 60, six-eighth playback corresponds to 180 slot BPM. Subdivision splits each slot evenly; ×2 is not a swing setting. See [meter and click units](/blog/2026-05-11-time-signatures-explained/).

## Verify before using the number

Fill the buffer with consecutive taps, start the click, and compare several bars. The click can begin at a different phase even when its tempo matches; line up a recognizable event before judging drift. If it gradually pulls ahead or behind, adjust with ±1 or ±5. A recording with rubato or changing tempo will not stay aligned with one fixed setting.

<p class="mb-blog-image"><img src="/blog/assets/metronome/metronome_tempo_120.png" alt="Metronome BPM display used for tapping"></p>
<p align="center"><em>Tap the BPM display, then verify the resulting click against the source.</em></p>

This metronome uses page timers. A background or busy tab can affect timing; tapping and checking playback is not a laboratory timing test. BPM, meter, subdivision, and accent are retained locally when storage is available.

## Use a task-appropriate tempo

For a difficult phrase, choose a tempo where you can hear the intended notes and articulation, then compare another attempt. Slowing a 120 BPM phrase to 90 and increasing by 5 is an optional workflow example, not a validated prescription or guarantee that accuracy transfers to the full speed. Keep the target melody explicit when using a pitch graph.

The [BPM guide](/blog/2026-05-08-bpm/) explains pulse units; the [metronome workflow](/blog/2026-05-16-how-to-use-metronome/) covers click setup and count-in behavior.

## References

- [Beat and tempo, Ableton Learning Music](https://learningmusic.ableton.com/make-beats/beat-and-tempo.html).
- [Time signature](https://en.wikipedia.org/wiki/Time_signature).
- Tap buffer, reset, range, and rounding checked against `src/tools/metronome.rs` on December 4, 2026.
