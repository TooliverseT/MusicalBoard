---
title: "Why Noise Changes a Pitch Trace: The Same 220 Hz Tone in Three Noise Tests"
date: 7 December 2026
tags: ["Vocal Pitch Monitor"]
excerpt: "Keep a 220 Hz target fixed and compare white noise, noise below 1 kHz, and 100 Hz hum. Sixteen downloadable WAVs and browser-checked results show why a pitch trace can jump, lose its main dots, or look steady at the wrong pitch."
---

**Noise can change a pitch trace even when the target note stays fixed.** This comparison helps you distinguish missing main dots from a confidently displayed wrong pitch.

We kept a synthetic 220 Hz tone at the same level, added three kinds of noise, and imported the files into [Vocal Pitch Monitor](/vocal-pitch-monitor/). At equal target and noise RMS, white noise produced many wrong main dots; noise restricted to frequencies below 1 kHz produced both wrong dots and gaps. A 100 Hz hum gave a steady reading near 110 Hz even when its RMS was 10 dB below the target.

The monitor estimates repetition in the input waveform. It does not know which component you intended to sing. These are controlled synthetic examples, with actual browser imports and reproducible detector results, rather than recordings of a singer or a test of a particular microphone.

## What stays fixed, and what changes

Every file contains the same four-second 220 Hz sine wave, corresponding to A3 with A4 = 440 Hz tuning. Its peak amplitude is 0.02, about −34 dBFS; its RMS is about −37 dBFS. The oscillator, duration, phase, and level stay fixed across all sixteen files.

We add one of three interference signals:

- **White noise:** a seeded Gaussian noise sequence with energy spread across the sampled frequency band.
- **Noise below 1 kHz:** the same white-noise sequence with Fourier components above 1,000 Hz removed. This puts more of its energy in the lower band for the same total noise RMS.
- **100 Hz hum:** a pure sinusoid, representing a regular interfering tone. It is a simplified hum example, without a real power supply's harmonics or changing level.

Each kind is tested at +20, +10, 0, −10, and −20 dB **signal-to-noise ratio (SNR)**. Here the signal is the known 220 Hz component, and noise means the added interference—even when that interference has a musical pitch of its own.

`SNR = 20 × log10(target RMS / noise RMS)`

At +20 dB, noise RMS is one tenth of target RMS. At 0 dB, they are equal. At −20 dB, noise RMS is ten times larger. The [signal-to-noise ratio definition](https://en.wikipedia.org/wiki/Signal-to-noise_ratio?oldformat=true) describes a ratio, so SNR alone does not tell you the file's absolute level or which frequencies contain the noise.

We do **not normalize each mixture**. Doing so would turn down the target as the added noise increases and introduce a second change. All files remain below clipping. They are mono, 44.1 kHz, 16-bit PCM WAVs, with 20 ms fades around the four-second mixture and 250 ms of silence at each end. Total duration is 4.5 seconds. SNR is set from the components before PCM rounding, outside the fades; measured mixture levels and file hashes are in the [input manifest](/blog/assets/vocal_pitch_monitor/noise-comparison/inputs.json).

## What the main dots actually showed

We used **Pitch gate 50%, Low A0, High C8**, with **Other pitches on and Highlight off**. The wide range lets unexpected high or low candidates remain visible. Highlight is disabled so a held reference overlay cannot be mistaken for a fresh detection.

Analysis uses 2,048-sample windows, about 46.44 ms, starting 1,103 samples apart, about 25.01 ms. We count the **157 windows fully inside 0.27–4.23 seconds**, excluding silence and fades. Each window belongs to one category:

- **Within 50 cents:** the selected main frequency is within half a semitone of the known 220 Hz target, using `1200 × log2(selected Hz / 220)`.
- **Outside 50 cents:** a main frequency is selected, but it falls outside that interval.
- **No main dot:** no retained candidate passes both the display gate and the selected pitch range. Gray secondary candidates may still be drawn.

The 50-cent tolerance is our comparison rule, not a musical recommendation or a built-in target score. The clean file selected 220.5 Hz in all 157 evaluated windows, about four cents above the known target.

| Added interference | SNR | Within 50 cents | Outside 50 cents | No main dot |
|---|---:|---:|---:|---:|
| None | — | 157 | 0 | 0 |
| White noise | +20 dB | 157 | 0 | 0 |
| White noise | +10 dB | 157 | 0 | 0 |
| White noise | 0 dB | 59 | 98 | 0 |
| White noise | −10 dB | 51 | 106 | 0 |
| White noise | −20 dB | 8 | 149 | 0 |
| Noise below 1 kHz | +20 dB | 157 | 0 | 0 |
| Noise below 1 kHz | +10 dB | 157 | 0 | 0 |
| Noise below 1 kHz | 0 dB | 39 | 40 | 78 |
| Noise below 1 kHz | −10 dB | 0 | 1 | 156 |
| Noise below 1 kHz | −20 dB | 0 | 1 | 156 |
| 100 Hz hum | +20 dB | 157 | 0 | 0 |
| 100 Hz hum | +10 dB | 0 | 157 | 0 |
| 100 Hz hum | 0 dB | 0 | 157 | 0 |
| 100 Hz hum | −10 dB | 0 | 157 | 0 |
| 100 Hz hum | −20 dB | 0 | 157 | 0 |

These exact-frequency categories come from the current Rust detector and display-selection functions compiled natively. We separately imported every WAV into the actual local release/WASM app in Chromium 145.0.7632.6 and checked every main dot's count, horizontal position, and vertical position against that run. The decoded browser sample rate was 44.1 kHz. Canvas positions are integer pixels, so this is a browser crosscheck of the trace, not an independent exact-Hz export from the graph. The [browser evidence JSON](/blog/assets/vocal_pitch_monitor/noise-comparison/browser-results.json) records settings, coordinates, decoding, and the comparison method.

<p class="mb-blog-image">
  <img src="/blog/assets/vocal_pitch_monitor/noise-comparison/noise-frame-outcomes.png" alt="Three stacked bar charts show correct, wrong, and missing main-pitch frames for five noise levels with the same 220 Hz target">
</p>
<p align="center"><em>Counts from the native detector, crosschecked against actual browser main dots. At Pitch gate 50%, equal SNR does not produce equal errors across these three interference signals.</em></p>

## A wrong trace can be steadier than a useful one

White noise at 0 dB SNR retained a main dot in every evaluated window, but only 59 of 157 dots were near the target. Many selected high frequencies. A full graph therefore did not mean successful tracking.

With noise below 1 kHz at the same SNR, 78 windows had no main dot. Those windows still contained audio, and the detector retained candidates in every evaluated window. The missing main dots arose during display selection, rather than from silent input or an empty stored analysis.

The 100 Hz hum at +10 dB SNR was different again: every main dot was outside the target interval, and the median selected frequency was about **109.98 Hz**. That is close to an octave below 220 Hz, rather than the exact 100 Hz interference frequency. Reading every wrong dot as the noise frequency would misdescribe the result.

<p class="mb-blog-image">
  <img src="/blog/assets/vocal_pitch_monitor/noise-comparison/noise-selected-traces.png" alt="Native selected frequencies over time show high-frequency errors with white noise, gaps with noise below 1 kHz, and a steady reading near 110 Hz with 100 Hz hum">
</p>
<p align="center"><em>Exact frequencies from the native run at window-start timestamps. The turquoise line is the known 220 Hz target. Purple dots show the selected main candidate; blank stretches can still contain gray secondary candidates in the browser.</em></p>

The detector uses autocorrelation: it compares the waveform with shifted copies and looks for repetition intervals. The [correlation definition in NumPy's documentation](https://numpy.org/doc/stable/reference/generated/numpy.correlate.html) illustrates the underlying shifted-product calculation; the detector here runs in Rust. This implementation keeps up to three candidates, then selects the strongest retained candidate inside Low–High that passes the display floor. Its relative correlation values are not probabilities that the intended note is correct.

Adding interference changes that comparison. A regular interfering waveform can produce a repeatable wrong candidate; random interference can produce scattered choices. These files demonstrate the outcomes for this implementation. They do not establish that hum is always worse than white noise, or identify a universal SNR threshold for vocal pitch detection.

<p class="mb-blog-image">
  <img src="/blog/assets/vocal_pitch_monitor/noise-comparison/hum100-snr-+10-browser.png" alt="Actual Vocal Pitch Monitor browser screenshot at gate 50 percent shows the 220 Hz target plus weaker 100 Hz hum mainly near A2 instead of A3">
</p>
<p align="center"><em>Actual browser import of the +10 dB hum file. The steady main trace near A2 is a detection result; the input's target component remains A3.</em></p>

The screenshot's take summary reports **99% within ±20 cents**, but that summary compares selected pitches with their nearest tempered notes. A stable A2 reading can satisfy it while missing the intended A3. Our table uses the known 220 Hz target instead.

## Does raising Pitch gate fix the gaps?

For **uploaded files**, moving Pitch gate filters already stored candidates. It does not remove noise, change the WAV, or rerun the analysis. A higher percentage makes the display more receptive; it is not a stricter confidence setting.

We checked 0%, 50%, and 100% in the browser for each file. For noise below 1 kHz at 0 dB SNR, changing from 50% to 100% removed all 78 missing main dots, but only 62 of 157 windows were then within 50 cents; the other 95 were wrong. A filled-in trace was still unreliable against the known target. The hum at +10 dB remained wrong in all 157 windows at both settings.

At the strict 0% setting, even the clean file had no main dots in the evaluated section. Candidates were stored, but none passed the approximately 0.98 display floor. The detector's correlation normalization and finite window matter here: a clean periodic tone is not guaranteed a retained candidate with relative strength of 1. Gray secondary dots can remain visible.

Before deciding that a gap means a weak voice or a bad microphone, compare a clean reference at the same settings. The [quiet-input level ladder](/blog/2026-10-28-quiet-pitch-detection-level-ladder-test/) varies absolute signal level; this experiment keeps the target fixed and varies interference. They answer different questions.

## Listen, download, and repeat

Start playback at a low volume: these are sustained synthetic tones and noise. These four players illustrate the main differences.

<p><strong>Clean 220 Hz reference</strong></p>
<audio controls preload="metadata" src="/blog/assets/vocal_pitch_monitor/noise-comparison/clean.wav"></audio>
<p><strong>White noise, 0 dB SNR</strong></p>
<audio controls preload="metadata" src="/blog/assets/vocal_pitch_monitor/noise-comparison/white-snr-+0.wav"></audio>
<p><strong>Noise below 1 kHz, 0 dB SNR</strong></p>
<audio controls preload="metadata" src="/blog/assets/vocal_pitch_monitor/noise-comparison/bandlimited-snr-+0.wav"></audio>
<p><strong>100 Hz hum, +10 dB SNR</strong></p>
<audio controls preload="metadata" src="/blog/assets/vocal_pitch_monitor/noise-comparison/hum100-snr-+10.wav"></audio>

Download the [clean reference WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/clean.wav). The full noise series is available below; column labels use the target/noise SNR defined above.

| Noise | +20 dB | +10 dB | 0 dB | −10 dB | −20 dB |
|---|---|---|---|---|---|
| White | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/white-snr-+20.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/white-snr-+10.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/white-snr-+0.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/white-snr--10.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/white-snr--20.wav) |
| Below 1 kHz | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/bandlimited-snr-+20.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/bandlimited-snr-+10.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/bandlimited-snr-+0.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/bandlimited-snr--10.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/bandlimited-snr--20.wav) |
| 100 Hz hum | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/hum100-snr-+20.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/hum100-snr-+10.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/hum100-snr-+0.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/hum100-snr--10.wav) | [WAV](/blog/assets/vocal_pitch_monitor/noise-comparison/hum100-snr--20.wav) |

For an exact-frequency comparison, download the [native summary CSV](/blog/assets/vocal_pitch_monitor/noise-comparison/native-summary.csv), [all-frame results JSON](/blog/assets/vocal_pitch_monitor/noise-comparison/native-results.json), and [standalone Rust runner](/blog/assets/vocal_pitch_monitor/noise-comparison/detector-reproduction.rs). Place the runner beside a supplied WAV and run:

```sh
rustc --edition=2021 -O -A warnings detector-reproduction.rs -o noise-pitch
./noise-pitch bandlimited-snr-+0.wav
```

The runner prints each window's start time, retained candidates, and selected main frequency at the three gate settings. It supports these supplied 44-byte-header, 44.1 kHz, mono PCM16 files. It is not a general WAV reader.

The [generation script](/blog/assets/vocal_pitch_monitor/noise-comparison/make_noise_pitch_fixtures.py) documents the oscillator, noise seed, filtering, levels, and measurement rules. In a repository checkout, it belongs at `scripts/make_noise_pitch_fixtures.py`; run it with Python, NumPy, Matplotlib, and rustc installed. It extracts the current source functions, so compare hashes when repeating the experiment after code changes. Browser evidence is collected separately with `python3 scripts/verify_noise_pitch_comparison.py` while serving a local release build.

## What to check in your own recording

Import the clean file first, then one noise file, into [Vocal Pitch Monitor](/vocal-pitch-monitor/). Set **50%, A0–C8, Other pitches on, Highlight off**. Compare the main purple dots with the known A3 row. Then move the gate to 100% on the same import and listen again. This lets you see whether extra dots recover the target or merely fill the screen.

For your own phrase, keep the microphone, distance, input level, and settings consistent while comparing recordings. Listen for an interfering tone or background sound before judging the trace. If the audio sounds steady while the graph jumps, treat the dots as a measurement to investigate. A narrow Low–High window can select a different retained candidate, but it cannot recover a target candidate that the detector never kept.

These results apply to imported synthetic files. Live microphone capture also uses level-dependent acceptance and may involve browser noise suppression and automatic gain control. Real voices add harmonics, vowels, breath, consonants, and room reflections. Browsers can also [resample decoded audio to the AudioContext sample rate](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData); record that rate before comparing with these 44.1 kHz results.

To hear how the graph responds to a sung scale, compare the clean recording and two noisy versions in the [same vocal take experiment](/blog/2026-12-14-vocal-pitch-background-noise-same-take/).

If your trace looks a clean octave away, the [220-to-440 Hz octave-error comparison](/blog/2026-11-11-pitch-detection-octave-error-220-440/) explores another source of wrong candidates. For this noise test, the useful lesson is concrete: **a steady trace, a complete trace, and a trace near the intended note are three separate observations**. Check which one you have before using the graph to guide a change in your singing.
