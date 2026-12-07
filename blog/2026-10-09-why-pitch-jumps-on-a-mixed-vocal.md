---
title: "Pitch Jumps on a Mixed Recording: Vocal Separation, Leakage, and Range Filters"
date: 09 October 2026
tags: ["Vocal Isolator"]
excerpt: "Compare a licensed clean vocal, a constructed vocal-and-bass mix, and actual browser separation. Listen to retained WAVs and distinguish reference-detector agreement from model or singing accuracy."
modified: 2026-12-04
---

A pitch detector does not identify the singer you intend to follow. On a mixed recording, bass, guitar, voice, and other periodic sounds can compete; even a single voice can produce an octave error. [Vocal Isolator](/vocal-isolation/) estimates a vocal stem locally, which can reduce competing sound but can also leave leakage and artifacts. A remaining pitch dip is not automatically a sung error.

## Pitch and spectrum have different jobs

The shared Pitch Monitor uses waveform autocorrelation: live windows have 4,096 samples; imports use 2,048 with fixed acceptance thresholds. Spectrum uses FFT separately. The Isolator roadmap has its own pitch-estimation path. Estimates from these paths can disagree; none recognizes the intended melody from a score.

For an A1 bass component at 55 Hz, harmonics can occur at 110 and 165 Hz, overlapping a vocal window. Restricting a display range can exclude some candidates, but cannot identify which in-range source is the voice. The [220/440 Hz experiment](/blog/2026-11-11-pitch-detection-octave-error-220-440/) also shows an octave ambiguity on synthetic input with no bass instrument.

<p class="mb-blog-image"><img src="/blog/assets/vocal_isolator/reference-mixture/separation-browser.png" alt="Actual browser separation controls and pitch roadmap for the licensed constructed mixture"></p>
<p align="center"><em>Actual Chromium/Linux separation of the retained constructed mixture, December 4, 2026. The clean vocal source, generated bass, and downloaded result are provided below.</em></p>

## Choose the appropriate mode

**Separate vocal from mix** runs an MDX-Net model through ONNX Runtime Web. It returns a vocal estimate and a stereo residual instrumental, calculated as original minus estimated vocal. Lead and backing singers are not separate outputs. **Reduce room noise** is a different, model-free profile-based pipeline for already dry recordings; it is not an instrument separator.

Use a file you have the right to edit. Imports must be decodable and fit both ten-minute and 50 MiB limits. Clips under three seconds are too short for this separation flow. A mono warning indicates limited stereo information, but the model can still process mono; it does not establish unusable quality.

The model paper describes the architecture family, not a validation of every output here. Model weights (about 30 MB), runtime, and app assets need network loading and can be cached. Audio is processed locally. Time depends on duration and device; the displayed estimate is not a guaranteed processing time.

## Read levels and leakage separately

| Field | Calculation meaning | What it does not establish |
|---|---|---|
| Vocal level | Estimated-vocal RMS relative to original RMS, in dB | Perceptual loudness or correctly isolated vocal percentage |
| Removed energy | Residual RMS relative to original RMS, in dB | Percentage of correctly removed non-vocal sources |
| Gap warning | Isolated level in classified gaps relative to voiced sections | Correct pitch tracking in every phrase |

A −6 dB RMS ratio means an amplitude ratio near one half. It does not mean half the instruments were removed. The leakage check needs at least ten voiced and ten qualifying gap frames. If the median gap level is above −20 dB relative to voiced sections, it warns **backing still audible**. If samples are insufficient, it reports that limitation. A favorable status remains a heuristic, not a ground-truth assessment.

Listen to sung phrases **and** gaps. Quiet gaps do not prove clean sung sections; a residual instrument in the same register can still affect the pitch estimate. Compare the original, isolated sound, and intended melody at the moment in question.

## A licensed vocal reference mixed with a known bass

This comparison uses an actual singing recording from **VocalSet: A Singing Voice Dataset**, by Julia Wilkins, Prem Seetharaman, Alison Wahl, and Bryan Pardo (2018), released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Original dataset and attribution](https://doi.org/10.5281/zenodo.1193957). We used the first six seconds of `FULL/female9/scales/straight/f9_scales_straight_a.wav`, adjusted its level, added 0.5 s of silence at each end, and duplicated it to stereo. We then added a generated 110 Hz bass with a 220 Hz harmonic. This is a **constructed mixture**, not a released song, a performance recorded for this article, or a practice log.

The clean vocal and generated backing are separately retained, so you can hear exactly what was mixed. [Attribution and reuse terms](/blog/assets/vocal_isolator/reference-mixture/LICENSE.md) and [source hash, ZIP verification, and exact edits](/blog/assets/vocal_isolator/reference-mixture/source.json) accompany the files.

**Clean vocal reference:**
<audio controls preload="none" aria-label="Licensed VocalSet clean vocal reference"><source src="/blog/assets/vocal_isolator/reference-mixture/vocal-reference.wav" type="audio/wav"></audio>

[Download vocal reference](/blog/assets/vocal_isolator/reference-mixture/vocal-reference.wav).

**Constructed vocal-and-bass mixture:**
<audio controls preload="none" aria-label="Constructed mixture of licensed vocal and generated bass"><source src="/blog/assets/vocal_isolator/reference-mixture/constructed-mix.wav" type="audio/wav"></audio>

[Download mix](/blog/assets/vocal_isolator/reference-mixture/constructed-mix.wav) · [Download the generated backing separately](/blog/assets/vocal_isolator/reference-mixture/backing-reference.wav).

**Actual browser-isolated output:**
<audio controls preload="none" aria-label="Actual browser-separated output from the constructed mixture"><source src="/blog/assets/vocal_isolator/reference-mixture/isolated-browser.wav" type="audio/wav"></audio>

[Download browser output](/blog/assets/vocal_isolator/reference-mixture/isolated-browser.wav).

On December 4, 2026, we imported the seven-second stereo mix into the local release build, ran **Separate vocal from mix** with the default Auto range, and used the visible WAV Download Isolated action. Chromium/Linux reported Vocal level **−12.4 dB**, Removed energy **−0.3 dB**, detected range **C4–D♯5**, and a **mono mix** warning. The slightly different backing levels in the two channels were still similar enough for the app's mono heuristic. Those warnings and ratios are observed UI outputs, not separation accuracy scores.

We then ran the same current shared import detector on the retained clean vocal, mix, and downloaded output. The reference supplied 241 qualifying pitch frames. A comparison frame agreed when it was within 50 cents of the reference estimate at the same time; missing output would count as nonagreement. No octave correction was applied.

| Audio analyzed | Agreement with reference estimate | Missing comparison estimates on those 241 frames |
|---|---|---|
| Constructed mix | 0 / 241 frames (0.0%) | 0 |
| Browser-isolated output | 215 / 241 frames (89.2%) | 0 |

<p class="mb-blog-image"><img src="/blog/assets/vocal_isolator/reference-mixture/reference-detector-comparison.png" alt="Native detector traces on the clean vocal, constructed mix and actual browser-isolated output, with reference agreement counts"></p>
<p align="center"><em>The separated WAV was produced by the actual browser tool. The plotted pitches and agreement counts come from an unchanged native reproduction of the shared import detector, not the Isolator roadmap's separate detector.</em></p>

The mixture estimate follows competing bass sound rather than the clean vocal in this fixture. The downloaded result agrees much more often, but 26 reference-detected frames still fall outside the 50-cent band. Inspect those sections against the clean vocal and listen for remaining leakage or damage; the difference alone does not identify its cause.

**89.2% is reference-detector agreement on one constructed example.** The clean vocal waveform is known, but its pitch estimates are not a manually annotated score. This percentage is neither human singing accuracy, the percentage of instruments correctly removed, nor model accuracy across songs. The browser output includes Auto-range postprocessing as well as model inference, so it does not isolate the neural model's contribution. This strong, simple generated bass also differs from a dense musical accompaniment.

[Actual browser record](/blog/assets/vocal_isolator/reference-mixture/browser-results.json), [frame-level comparison and denominator](/blog/assets/vocal_isolator/reference-mixture/comparison-results.json), and [unchanged detector reproduction](/blog/assets/vocal_isolator/reference-mixture/detector-reproduction.rs) preserve the experiment. To repeat, import the supplied mix, separate with Auto, download WAV, and compare all three retained sources. Check your own source and musical target before using a separated track as a pitch reference.

## Range is postprocessing, not a new model run

Auto, six reference presets, or Custom select an expected pitch span. The range is widened by two semitones for pitch candidates. A high-pass filter starts three semitones below the lower endpoint, with a minimum cutoff of 60 Hz. For a C3 lower endpoint, the calculated cutoff is about 110 Hz. Filtering attenuates content near the cutoff too; it does not leave every vocal component unchanged.

The model runs the same way regardless of this range. After processing, **Apply new range** reapplies filtering and roadmap analysis without another model inference. This can exclude low residual candidates; it cannot separate guitar from voice when both occupy the selected band or recover model damage.

<p class="mb-blog-image"><img src="/blog/assets/vocal_isolator/vocal_range_filter_band.png" alt="Concept range band and high-pass cutoff for C3 to C5"></p>
<p align="center"><em>Postprocessing restricts candidate pitches and attenuates low frequencies. The diagram is not a measurement of source-separation quality.</em></p>

Choose the source recording's expected span, not a category inferred from your own voice. A warning when many estimated voiced frames fall outside the range is a prompt to check the selection. Auto also relies on estimated pitches; it is not a voice-type diagnosis.

## Compare and save explicitly

1. Load a short appropriate mix and separate with Auto as an initial choice.
2. Read the status, then listen to both phrases and gaps. Treat a favorable status as one check.
3. Compare roadmap differences with the audible intended melody. Either original or isolated estimate can be wrong.
4. If useful, adjust the expected range and Apply new range. Recheck the sound, not only the line.
5. Download the result or **Save Vocal as Take** into a separate A–D slot. Instrumental can be downloaded or sent to backing; it is a residual estimate and can contain vocal leakage.

Previewing Isolated does not replace a Controller source slot. A saved vocal can use the take cache's expiry check; the full instrumental is temporary unless downloaded or explicitly used as backing. Keep the original. See [take comparison](/blog/2026-09-25-takes-a-d-compare-vocal-sessions-browser/) and [backing controls](/blog/2026-09-21-backing-track-under-vocal-take-browser/).

## References

- [KUIELab-MDX-Net architecture paper](https://arxiv.org/abs/2111.12203) — model-family context, not site-specific output validation.
- [Autocorrelation](https://en.wikipedia.org/wiki/Autocorrelation) — shared monitor's period calculation.
- Modes, residual ratios, leakage checks, range filtering, and storage checked against `src/tools/vocal_isolation/` on December 4, 2026.
