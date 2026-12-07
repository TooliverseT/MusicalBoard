---
title: "Browser Auto-Tune: Set the Allowed Notes, Compare, and Save the Result"
date: 21 May 2026
tags: ["Auto-Tune"]
excerpt: "Use key, scale, Strength, Retune speed, and Tolerance on a dry vocal. Separate processed audio from a saved take, and interpret the roadmap without treating correction as singing improvement."
modified: 2026-12-04
---

[Auto-Tune](/auto-tune/) processes a loaded recording locally. It chooses targets from your selected key and scale; it does not know the intended melody. A corrected file can move toward an allowed note while still choosing the wrong note for the song. Keep the dry original and compare the same phrase.

## Load the appropriate input

Record or import a short dry single-voice take from the shared Controller. A full mix is processed as a whole and can confuse pitch tracking. The engine uses a YIN-family estimator and TD-PSOLA resynthesis. It aims to retain vocal character, but this guide does not establish formant preservation or listener-rated naturalness for every input. Consonants, noise, fast changes, and ambiguous periods can create gaps or artifacts.

<p class="mb-blog-image"><img src="/blog/assets/auto_tune/auto_tune_controls_overview.png" alt="Auto-Tune key, scale, sliders, and apply control"></p>
<p align="center"><em>Load audio, then choose the allowed notes and correction settings before applying.</em></p>

## Key and scale define allowed notes

Choose the key and scale from the actual melody, including notes that fall outside a simple diatonic pattern. Major, minor, modal, pentatonic, blues, and Chromatic options allow different sets. A genre label alone does not determine the correct set. Chromatic allows every semitone, but it is not a guarantee of the intended note or protection for deliberate inflections.

## The three controls

**Strength, 0–100%**, controls how much of the requested center correction is applied. Zero requests no correction; a higher value does not guarantee exact zero measured pitch error in the resynthesized output.

**Retune speed, 0–100%**, controls center smoothing. Here, 0% disables it; larger percentages smooth over a longer interval. The percentage is not a live latency or a promised arrival time. Forward/backward processing can affect sound before a transition as well as after it. See the [step-response experiment](/blog/2026-11-20-auto-tune-retune-speed-step-response/) for this behavior.

**Tolerance, 0–100 cents**, defines a dead zone in the center-to-target calculation. It does not guarantee that every transition already on the intended notes remains unchanged after smoothing, target selection, and synthesis. Retained vibrato or ornaments depend on these operations and the source, not just the slider label.

The first-visit defaults are Strength 75%, Retune speed 55%, and Tolerance 25 cents; saved settings may load instead. Use a preset as a starting combination, then listen. The [35-cent tone test](/blog/2026-10-17-auto-tune-synthetic-tone-before-after/) shows why an app average can differ from an independent measurement.

<p class="mb-blog-image"><img src="/blog/assets/auto_tune/auto_tune_sliders.png" alt="Auto-Tune Strength, Retune speed, and Tolerance controls"></p>
<p align="center"><em>The sliders request processing behavior. Their values do not establish naturalness or exact accuracy of the output.</em></p>

## Apply, preview, and save

1. Load a source and set the allowed notes and sliders. Apply becomes available when audio is loaded.
2. Press **Apply Auto-Tune** and wait for local processing. A longer source or slower device can take more time.
3. Compare the gray original and pink corrected pitch traces on the roadmap, then listen with **Load Original** and **Load Auto-Tuned** at the corresponding moment.
4. For changed settings, **Apply Again** starts from the retained original rather than stacking correction on the previous output.
5. **Download Auto-Tune** exports the result as MP3, WAV, OGG, or M4A. **Save Auto-Tuned as Take** writes it into a chosen A–D slot after slot/name selection.

Previewing with Load Auto-Tuned does not replace a slot's source. Controller Download exports the selected slot, so use the result download or save the corrected file to a slot first. Preserve the original in a different slot if comparing your performance.

## What the roadmap can establish

A separation between traces indicates a difference between estimated pitches before and after processing. It does not prove a vocal fault, identify a correct target melody, or tell you where repetition will give lasting improvement. Overlapping lines can mean little change or a different estimator limitation; gaps can mean no accepted voiced estimate.

<p class="mb-blog-image"><img src="/blog/assets/auto_tune/auto_tune_pitch_roadmap.png" alt="Gray original and pink corrected estimated pitch traces"></p>
<p align="center"><em>The roadmap compares estimated pitch in two digital versions. It does not measure improvement in unprocessed singing.</em></p>

Compare transitions, consonants, timbre, and intended notes in the original and output. To inspect singing, make a separate unprocessed attempt with the same reference and conditions. The [intonation guide](/blog/2026-05-01-vocal-intonation/) keeps the musical target explicit.

## References

- [YIN estimator paper, de Cheveigné and Kawahara (2002)](https://doi.org/10.1121/1.1458024) — estimator family, not validation of this tool.
- [PSOLA](https://en.wikipedia.org/wiki/PSOLA) — synthesis approach.
- [Pitch correction](https://en.wikipedia.org/wiki/Pitch_correction) — general processing context.
- The linked sustained-tone and step-response experiments document their synthetic inputs and implementation-specific limits.
