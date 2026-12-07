---
title: "Mic Room Diagnostics: Noise, Clap Decay, and Voice-Input Checks"
date: 30 May 2026
tags: ["Mic Room Diagnostics"]
excerpt: "Read three browser input checks as signal heuristics. Understand the clap estimate’s sampling and fallback limits, and compare repeat runs without treating readiness as an acoustic certification."
modified: 2026-12-04
---

[Mic Room Diagnostics](/mic-room-diagnostics/) checks background level, a clap's level decay, and a short voice input. It calculates a readiness summary locally. **It does not measure monitoring latency, certify a microphone, or diagnose your voice.** The results depend on the device's capture processing as well as the room.

## Prepare one comparable setup

Select the intended microphone in Pitch Controls. Stop Controller capture or playback before starting diagnostics. Keep the device, input gain, distance, and room conditions consistent between runs. A change in any of these can change the readings independently of room acoustics.

## Noise: five quiet seconds

Remain quiet for the five-second measurement. The app averages input RMS and expresses it in dBFS; **−45 dBFS or lower** passes its threshold. Hum and broadband-noise flags are heuristics, not identification of a particular appliance. If the level is high, compare another location or equipment setting and listen to the original sound.

A dBFS value is relative to digital full scale, not calibrated room sound pressure. Automatic gain or noise suppression can affect it. A passed noise check does not guarantee clean quiet consonants or accurate pitch detection.

## Clap: a sampled decay estimate

Start the check and clap once. Peak amplitude above 0.15 full scale triggers capture. The level curve is sampled at approximately 50 ms intervals. The routine finds RMS crossings **5 and 25 dB below the peak**, then multiplies the time between them by three to estimate 60 dB decay. If that crossing is absent, it uses a fallback that can reach **8,000 ms**.

The displayed pass threshold near 500 ms is an app rule, not a standards-grade RT60 test. Sampling phase, clap level, noise, reflections, and device processing can alter the estimate. **Retry needed** follows a capture timeout; a number can still be displayed after fallback. Do not assume a displayed result means a clean 25 dB decay was observed.

The [64-case clap experiment](/blog/2026-11-23-quiet-room-clap-test-decay/) supplies reproducible level curves and the copied calculation. It replaces the earlier simplified table in this guide: a nominal 500 ms curve does not always yield 600 ms, and long fallback values do not establish a long-reverberation room. Repeat comparable claps and inspect noise before deciding on room changes.

## Voice input: five seconds

Speak “Pa Pi Pu Pe Po” at a comfortable representative volume. The tool checks low input, low-frequency bursts, and samples near **0.98 full scale** for clipping. These flags do not identify a vocal-technique cause. If clipping is flagged, compare a lower device gain; if bursts are audible, compare mic angle, distance, or a pop filter. Change one setting and rerun before concluding it helped.

<p class="mb-blog-image"><img src="/blog/assets/mic_room_diagnostics/three_check_flow.png" alt="Noise, clap, and voice-input check sequence"></p>
<p align="center"><em>Three input checks use app thresholds. A pass is not an acoustic or vocal-health certification.</em></p>

## Report and history

The report includes a 0–100 score, radar chart, use-case bars, summary fields, and suggested actions. The score combines heuristic penalties; the Vocal Practice bar uses a stricter rule than some other use cases. It has not been validated as a probability that a recording will be usable.

The last ten reports are retained locally when storage is available. Export PNG or text to compare conditions. A lower noise value or shorter decay is an observation under that setup, not proof that every vocal recording improved.

<p class="mb-blog-image"><img src="/blog/assets/mic_room_diagnostics/report_score_radar.png" alt="Diagnostics report with scores and measured fields"></p>
<p align="center"><em>Compare the fields and conditions behind the score, especially after a change in gain or placement.</em></p>

After checking input, use [Singing Recorder](/singing-recorder/) for an original listening sample. Pitch gate changes pitch acceptance; Spectrum floor changes retained spectrum bins. Neither removes noise from that source recording. Use the [monitoring guide](/blog/2026-05-10-vocal-monitoring/) for headphone routing and delay.

## References

- [Web Audio API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API) — digital browser input.
- [Reverberation](https://en.wikipedia.org/wiki/Reverberation) — general context, not validation of this clap routine.
- The linked 64-case experiment and `src/tools/mic_diagnostics.rs` define the implementation-specific sampling and limits.
