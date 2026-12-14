---
title: "Background Noise and Vocal Pitch Tracking: One Sung Scale, Three WAVs"
date: 14 December 2026
tags: ["Vocal Pitch Monitor"]
excerpt: "Listen to the same sung scale clean and with two levels of added noise. Compare its pitch dots in Vocal Pitch Monitor and see what refills the gaps when you raise Pitch gate."
---

**Background noise can change a vocal pitch graph while the singing stays the same.** With one recorded scale, raising Pitch gate filled 35 missing dots. Only three of the added dots landed within 50 cents of the clean trace.

You can hear the difference and repeat the import in [Vocal Pitch Monitor](/vocal-pitch-monitor/). The [original A6 test](/blog/2026-12-07-noise-pitch-trace-same-target-test/) used a fixed 220 Hz tone. This time the input is a sung scale with changing notes and harmonics. Every file contains the same vocal samples before final PCM rounding.

## Listen to the same take three ways

The clean input is a six-second excerpt from the [VocalSet singing voice dataset](https://doi.org/10.5281/zenodo.1193957). We reused the gain-adjusted reference from the [mixed-vocal comparison](/blog/2026-10-09-why-pitch-jumps-on-a-mixed-vocal/), took one of its two identical channels, and kept the half-second of silence at each end. Each file is a seven-second, 44.1 kHz mono PCM16 WAV. The recording credit and reuse terms accompany all three files. [Attribution and edits](/blog/assets/vocal_pitch_monitor/vocal-noise/LICENSE.md)

For the two mixtures, we made one seeded noise sequence, removed Fourier components above 1 kHz and at DC, and faded its edges over 20 ms. We added that same sequence at two levels during the six-second excerpt. At **+10 dB signal-to-noise ratio (SNR)**, the added noise RMS is about 32% of the vocal RMS. At **0 dB SNR**, their RMS values are equal. Those ratios use the entire six-second excerpt, and the ratio within a short analysis window varies as the voice changes. We kept the vocal level fixed and left headroom in all three mixtures. [Input settings and WAV hashes](/blog/assets/vocal_pitch_monitor/vocal-noise/inputs.json)

Start playback quietly and listen to the same stretch in each file. The background grows while the singer's timing stays aligned.

<p><strong>Clean vocal reference</strong></p>
<audio controls preload="metadata" aria-label="Clean VocalSet sung scale" src="/blog/assets/vocal_pitch_monitor/vocal-noise/vocal-clean.wav"></audio>
<p><a href="/blog/assets/vocal_pitch_monitor/vocal-noise/vocal-clean.wav" download="vocal-clean.wav">Download the clean WAV</a></p>

<p><strong>Same vocal with noise at +10 dB SNR</strong></p>
<audio controls preload="metadata" aria-label="Same sung scale with added noise at plus ten dB SNR" src="/blog/assets/vocal_pitch_monitor/vocal-noise/vocal-noise-10db-snr.wav"></audio>
<p><a href="/blog/assets/vocal_pitch_monitor/vocal-noise/vocal-noise-10db-snr.wav" download="vocal-noise-10db-snr.wav">Download the +10 dB SNR WAV</a></p>

<p><strong>Same vocal with noise at 0 dB SNR</strong></p>
<audio controls preload="metadata" aria-label="Same sung scale with added noise at zero dB SNR" src="/blog/assets/vocal_pitch_monitor/vocal-noise/vocal-noise-0db-snr.wav"></audio>
<p><a href="/blog/assets/vocal_pitch_monitor/vocal-noise/vocal-noise-0db-snr.wav" download="vocal-noise-0db-snr.wav">Download the 0 dB SNR WAV</a></p>

## A gap and a different note tell you different things

We used **Low A0, High C8, Other pitches on, Highlight off**. The wide range exposes estimates far above or below the singing range. The detector analyzes 2,048 samples at a time, with 1,103 samples between window starts. At 44.1 kHz, those are about 46 ms and 25 ms respectively.

The clean file at **Pitch gate 50%** supplies the reference dots. We compared the other readings at the same window starts and counted the 239 windows fully inside the excerpt. The clean trace had a main dot in all 239, including the very high estimates visible near the opening. The table measures **agreement with the clean detector reading**. Each row counts dots within 50 cents of that reading, dots farther away, and windows with no purple main dot. Gray candidates can still be visible in the last category.

| WAV | Pitch gate | Within 50 cents of clean | Farther away | No main dot |
|---|---:|---:|---:|---:|
| Clean reference | 50% | 239 | 0 | 0 |
| Clean reference | 100% | 239 | 0 | 0 |
| +10 dB SNR | 50% | 195 | 9 | 35 |
| +10 dB SNR | 100% | 198 | 41 | 0 |
| 0 dB SNR | 50% | 81 | 56 | 102 |
| 0 dB SNR | 100% | 95 | 144 | 0 |

We ran the repository's Rust detector and display selection to get the exact frequencies used in the counts. We then imported all three WAVs into a local release build in Chromium and checked every purple dot's position against the run at both settings. The browser evidence records the plotted positions in pixels. [Frame CSV](/blog/assets/vocal_pitch_monitor/vocal-noise/native-frames.csv) · [Count summary](/blog/assets/vocal_pitch_monitor/vocal-noise/native-summary.json) · [Browser observations](/blog/assets/vocal_pitch_monitor/vocal-noise/browser-results.json)

<p class="mb-blog-image">
  <img src="/blog/assets/vocal_pitch_monitor/vocal-noise/vocal-noise-traces.png" alt="Three aligned pitch plots show the clean scale and the same scale with plus ten and zero dB signal-to-noise ratios at Pitch gate 50 percent">
</p>
<p align="center"><em>Native main-dot frequencies at Pitch gate 50%. In the lower panels, the faint turquoise clean trace stays fixed while the purple dots show the noisy file's estimates.</em></p>

## What changes when you raise Pitch gate

On an uploaded file, moving Pitch gate changes which stored candidates qualify for display. The imported audio stays the same. At +10 dB SNR, going from 50% to 100% filled 35 gaps. Three of those added dots were within 50 cents of the clean reading, and 32 were farther away. At 0 dB SNR, it filled 102 gaps, with 14 added dots near the clean reading.

Try pausing near **2.08 seconds** in the 0 dB file. For one analysis window there, the clean file's main reading was about **332 Hz**. The noisy file had no main dot at 50%, then showed about **100 Hz** at 100%. The singer's contribution to that window is the same in both files. If you saw the lower dot in isolation, you might spend time correcting a pitch change introduced by the analysis of the mixture.

<p class="mb-blog-image">
  <img src="/blog/assets/vocal_pitch_monitor/vocal-noise/noisy-vocal-browser.png" alt="Actual Vocal Pitch Monitor graph showing gaps and scattered purple main dots for the zero dB vocal mixture at Pitch gate 50 percent">
</p>
<p align="center"><em>The 0 dB mixture imported into the browser at Pitch gate 50%. Purple marks the main candidate. Gray marks the other visible candidates.</em></p>

## Try this on a phrase you are practicing

1. Import the clean WAV first and notice the note changes around the middle of the file.
2. Import the +10 dB WAV into another take slot. Keep the pitch range and gate identical, then listen back at the same time in both takes.
3. Raise Pitch gate on the noisy take and check the newly visible dots. Compare them with the clean take and with the sound you hear.

For your own practice, use a short phrase with a known starting note. When an unexpected dot appears, replay that moment first. If the background is getting in the way, record another take in a quieter setting and compare the same phrase with the same display settings. For trouble on quick note changes, use the [short notes and slides experiment](/blog/2026-12-10-pitch-trace-short-notes-steps-slides/) to check what the analysis window can show.

This experiment covers one singing excerpt and one shaped noise sequence. Room sound, microphone processing, and different vowels or registers can change the trace. Live microphone capture has its own input thresholds, so use these imports as a starting point for interpreting a graph.

For exact settings, download the [generation script](/blog/assets/vocal_pitch_monitor/vocal-noise/make_vocal_noise_comparison.py) and the [standalone Rust runner](/blog/assets/vocal_pitch_monitor/vocal-noise/detector-reproduction.rs). In a repository checkout, run `python3 scripts/make_vocal_noise_comparison.py` with NumPy, Matplotlib, and rustc. Serve a local release build and run `python3 scripts/verify_vocal_noise_comparison.py` with Playwright and Chromium to reproduce the browser check.
