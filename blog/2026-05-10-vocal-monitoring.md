---
title: "Browser Vocal Monitoring: Headphones, Delay, and Playback"
date: 10 May 2026
tags: ["Singing Recorder"]
excerpt: "Route the live microphone to headphones, distinguish monitoring from recorded playback, and assess delay on your own device without assuming a fixed latency or a singing benefit."
modified: 2026-12-04
---

**Monitoring** routes live microphone input to your output while capture is active. **Playback** plays a retained take afterward. In [Singing Recorder](/singing-recorder/), these have separate controls and volumes. Monitoring adds the microphone signal to the self-voice you already hear; it does not replace bone conduction or make the headphone signal a complete assessment of your singing.

## Set up a short check

1. Connect headphones, preferably wired if delay is a concern. Keep output low at first; a percentage is not a calibrated sound-pressure level.
2. Choose an empty take slot, enable the microphone, and allow browser permission.
3. Enable the monitor button and open its level slider. Increase only to a comfortable level.
4. Speak or sing an easy short phrase. If the return sounds distracting or delayed, turn monitoring off and review playback instead.

The monitor preference and output level are stored locally when storage is available. If the mic is inactive, enabling the preference does not itself produce a live signal. A permission or audio-resume problem on mobile may require another user tap; behavior varies by browser.

<p class="mb-blog-image"><img src="/blog/assets/singing_recorder/monitoring_latency.png" alt="Recorder controls including microphone, monitor, and separate volume controls"></p>
<p align="center"><em>Use the monitor control for live input and the playback control for a retained take. This screenshot does not measure latency.</em></p>

## Delay is device-dependent

The microphone-to-headphone path includes capture, buffering, browser processing, and output. Neither AudioContext `baseLatency` nor `outputLatency` alone measures that full round trip. **The site does not measure or promise 30 ms monitoring latency.** Bluetooth can add delay; wired headphones do not guarantee a particular value either.

If a returned voice distracts your timing, use direct monitoring on an audio interface if available, or disable browser monitoring. The live pitch graph's requested 25 ms analysis interval is separate from the audio-monitoring path and is not a latency measurement.

## Prevent feedback and distinguish the signals

Use headphones for monitoring. With speakers, microphone pickup can form an escalating feedback loop. Monitoring off avoids that return path, but speakers can still bleed backing tracks, piano, or clicks into the saved microphone take. Headphones reduce this source of contamination; they do not remove room noise or guarantee isolation.

Live monitoring is useful for checking what the microphone picks up, including obvious plosives or unwanted room sound. It does not identify breath support, vocal health, or correct intonation automatically. If you adjust placement, compare the original recordings under the same settings rather than assuming a quieter graph means better technique.

## Combine tools in the same page

On the home dashboard, the Controller, Pitch Monitor, Piano, and other tools share the active microphone and take state. A separate browser tab has its own page state; it does not automatically share live history. Review a retained phrase using the progress bar or A↔B loop in the [recorder guide](/blog/2026-05-06-singing-recorder/).

For pitch, compare the trace with a named reference note. For spectrum, compare the same vowel, level, and microphone placement; a spectral change does not by itself locate a register transition. A detected RANGE is not a safe-range or strain test. Choose monitoring because the returned sound helps your current task, and use playback when it does not.

## References

- [AudioContext baseLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/baseLatency).
- [AudioContext outputLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/outputLatency).
- [Browser audio-production latency discussion, W3C workshop](https://www.w3.org/2021/03/media-production-workshop/talks/ulf-hammarqvist-audio-latency.html) — context, not a measurement of MusicalBoard.
