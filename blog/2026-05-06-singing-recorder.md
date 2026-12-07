---
title: "Singing Recorder: Record, Import, Replay, and Save an Original Take"
date: 06 May 2026
tags: ["Singing Recorder"]
excerpt: "Use empty A–D slots, optional headphone monitoring, upload limits, playback navigation, and downloads. Preserve the original and choose one listening question without treating recording as guaranteed improvement."
modified: 2026-12-04
---

[Singing Recorder](/singing-recorder/) records microphone audio and loads existing files for local playback and analysis. Start with an empty slot so you can keep a reference take. This guide covers capture and saving; the [A–D comparison guide](/blog/2026-09-25-takes-a-d-compare-vocal-sessions-browser/) explains a fair listening comparison.

## Before capture

Use a quiet space and headphones if you enable monitoring or play backing. Choose a microphone position that gives a clear signal without plosive thumps or clipping; 15–20 cm is only a possible starting point, not a requirement for every microphone. Keep the position similar across comparison takes.

Your live voice includes airborne and bone-conducted sound. Playback is the microphone's recording, colored by its response, placement, room, and any device processing. It is comparison material, not an exact reconstruction of what every listener hears.

<p class="mb-blog-image"><img src="/blog/assets/singing_recorder/browser_singing_environment.png" alt="Example browser recording setup with headphones and microphone distance"></p>
<p align="center"><em>Use this as a setup example. Check the recorded level and sound on your own microphone.</em></p>

## Record into an empty slot

1. Open **Takes and backing** and select an empty A–D slot. Recording or uploading into an occupied selected slot asks for overwrite confirmation; the other slots do not shift.
2. Press the microphone icon and allow access. Capture starts without waiting for you to sing; the take stops automatically at 10 minutes.
3. If useful, enable headphone monitoring and start its level low. Browser monitoring has device-dependent delay; leave it off if it distracts you. See [monitoring and latency](/blog/2026-05-10-vocal-monitoring/).
4. Press the mic control again to stop. Name the take and play it back before beginning another recording.

If permission or audio startup fails, check the browser's site permission and input device, then retry from a user gesture. Browser support and device behavior vary; this guide does not promise identical recording formats or delay on every platform.

## Import a file

Select an empty slot, then choose Upload. The limits are 10 minutes and 50 MiB (shown as 50 MB in the interface). Decoding depends on browser codec support. A filename extension alone does not establish decodability; converting an unsupported source to WAV or MP3 can be a troubleshooting step. Upload here means loading a local file into the browser, not submitting a take to our servers.

Analysis is estimated from the audio. A mixed recording can track accompaniment rather than your voice, and an isolated vocal can contain residual instruments. Listen to the original and check the [mixed-vocal detection guide](/blog/2026-10-09-why-pitch-jumps-on-a-mixed-vocal/) if the trace is implausible.

## Navigate playback and repeat a section

Play/pause resumes from the current playhead. The transport can jump to start or skip ±10 seconds. Click or drag the progress bar to seek; hovering reveals a waveform minimap. For a section loop, enable **A↔B**, set markers on the pinned minimap, and playback returns from B to A. While looping, use the minimap for scrubbing and marker changes.

<p class="mb-blog-image"><img src="/blog/assets/singing_recorder/singing_recorder_controls.png" alt="Earlier Singing Recorder control strip"></p>
<p align="center"><em>The control strip groups capture, monitoring, playback, and file actions. Current takes are selected separately in Takes and backing.</em></p>

A timestamp helps locate a phrase, but precise on-screen time does not establish sample-accurate listening or detector accuracy. An independently started metronome is not automatically aligned with an imported recording. Use the original/backing reference for timing comparisons rather than assigning an entry error from two unrelated starts.

## Choose one listening question

Ask whether a particular note matched its intended reference, a phrase ended earlier than planned, or a consonant sounded clear. A graph can help locate a segment; it cannot diagnose breath support or tell you which technique change to make. Nearest-note cents and SCORE do not grade the intended melody. Listen to uncorrected audio when assessing your singing, since Auto-Tune changes the file.

Recording gives you evidence to review. The [three-study review](/blog/2026-12-01-self-recording-singing-accuracy-research/) explains why that is different from evidence that daily playback improves everyone’s accuracy. The workflow here is a practical suggestion, not a validated training intervention.

## Download and retain

Open Download, select a filled slot, then choose **Original**, MP3, WAV, OGG, or M4A. Original preserves source bytes; conversion formats decode and re-encode locally. WAV does not restore detail already lost in a compressed capture. See [export formats](/blog/2026-05-14-audio-export-format-singing/) for the current output settings.

Takes can survive refresh through local browser caching. Expiry is checked on restore, roughly 24 hours from the last persistence timestamp, and later saves can renew it. Browser cleanup can remove data sooner. Download important recordings; use per-slot ×, Delete all, or site-data controls for deliberate deletion. Closing the tab does not promise immediate erasure.

## References

- [MediaRecorder API, MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder).
- [Web Audio API, MDN](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API).
- [IndexedDB, MDN](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API).
- [Self-recording research and evidence limits](/blog/2026-12-01-self-recording-singing-accuracy-research/).
