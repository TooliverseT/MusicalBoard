---
title: "MusicalBoard Guide: Choose Among 11 Browser Audio Tools"
date: 30 April 2026
tags: ["MusicalBoard"]
excerpt: "A directory of MusicalBoard’s 11 tools: recording, pitch, spectrum, timing, reference notes, processing, and microphone checks. Choose a starting page and understand what the readouts cannot establish."
modified: 2026-12-04
---

[MusicalBoard](/) provides 11 browser tools for recording, inspecting, and processing audio, plus reference notes and rhythm playback. You can use a dedicated page for one task or arrange tools together on Home. Audio processing is local; takes are not sent to our servers for analysis. This guide is a directory, not evidence that using the tools improves singing.

## Choose the tool for the question

| Your question | Start here | What to check alongside the result |
|---|---|---|
| How do I record or import a phrase? | [Singing Recorder](/singing-recorder/) | Empty A–D slot, permission, original playback, download |
| Which note did the detector estimate? | [Vocal Pitch Monitor](/vocal-pitch-monitor/) | Intended note, octave errors, Low–High, Pitch gate |
| Which frequencies are prominent? | [Vocal Spectrum](/audio-spectrum-analyzer/) | Vowel, mic/gain, range, floor; PEAK need not be F0 |
| Which detected notes filled this session? | [Vocal Range Test](/vocal-range-test/) | Accepted-frame gates; comfort is not measured |
| Can I hear a reference note or chord? | [Virtual Piano](/virtual-piano/) | Finite sampled notes, Sustain, keyboard mode, chord slots |
| Can I hear a pattern through several roots? | [Vocal Scales](/vocal-scales/) | Ordered steps, Root/Now/Next, tempo, comfortable full span |
| Can I keep a click reference? | [Online Metronome](/online-metronome/) | Beat unit, meter, subdivision, browser timer limits |
| Can I match a note I just heard? | [Sight Singing](/sight-singing/) | Explicit target and three-second hold; not an absolute-pitch test |
| What does pitch correction change? | [Auto-Tune](/auto-tune/) | Key/scale, dry single voice, original vs corrected playback |
| Can I separate a vocal or reduce noise? | [Vocal Isolator](/vocal-isolation/) | Separation vs denoising, residual sound, artifacts |
| What might affect this microphone recording? | [Mic & Room Diagnostics](/mic-room-diagnostics/) | Noise, clap decay estimate, voice/plosives/clipping; no latency test |

<p class="mb-blog-image"><img src="/blog/assets/musicalboard/musicalboard.png" alt="Earlier MusicalBoard dashboard with seven core tools visible"></p>
<p align="center"><em>This earlier screenshot shows seven core tools. The current site has 11 tool pages, and Home lets you choose which windows to display.</em></p>

## Home and dedicated pages

Home has purpose-based layouts and a sample that you can load without microphone access. Choose a preset, then keep the tools you need. Dedicated pages offer a focused interface and their own help. The [Home/tool-page guide](/blog/2026-09-24-home-studio-help-tour-vs-tool-pages/) explains navigation; the [preset guide](/blog/2026-09-20-home-practice-layout-presets-four-workflows/) explains which windows each layout opens.

For a short comparison, choose a piano reference, record original Take A, and listen to one phrase. Use the pitch monitor only after checking that its detected note matches the reference. Record B in an empty slot, set both playheads to corresponding sections, and compare. This is a suggested workflow, not a tested training program.

## Read estimates as estimates

Nearest-note cents and Range Map SCORE do not recognize the intended melody. A correctly centered wrong note can score highly. Spectrum shape does not diagnose support, tension, or healthy technique. Range Map color does not identify tessitura or a voice type. Reference playback and listening give those numbers context.

Browser, microphone, codec, device, and tab activity affect results. A 25 ms analysis timer is not a guarantee of microphone-to-screen delay, and browser monitoring is not latency-free. Use headphones for monitoring and turn it off if the returned sound distracts you.

## Local processing and storage

Local analysis does not mean nothing is stored. A–D takes and backing can be cached in IndexedDB for restoration in the same browser. Expiry is checked when restoring against the last persistence timestamp; closing a tab does not guarantee immediate deletion. Settings use browser storage too. Download audio you want to keep and use explicit deletion or site-data controls when you want to clear it. See [what survives a refresh](/blog/2026-10-04-browser-session-layout-takes-backing-persistence/).

The app and some assets or model files need network loading. Already loaded processing can continue without a server analysis round trip, but that is not a promise that every tool works offline from a fresh visit. No account is required. The site's privacy page explains non-audio website services separately.

## References

- [Web Audio API, MDN](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API) — browser audio graph.
- [MediaRecorder, MDN](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder) — capture formats depend on browser support.
- [IndexedDB, MDN](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API) — local browser data storage.
