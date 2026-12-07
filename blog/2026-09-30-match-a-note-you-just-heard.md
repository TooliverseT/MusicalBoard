---
title: "Sight Singing: Target-Relative Median, Accepted Samples, and Session Scores"
date: 30 September 2026
tags: ["Sight Singing"]
excerpt: "Interpret a three-voiced-second note match, the ±15-cent sample fraction, feedback labels, and session weighting without treating them as full-song grading or technique diagnosis."
modified: 2026-12-04
---

[Sight Singing](/sight-singing/) plays a target piano note from your chosen range, then estimates your attempt with a YIN-family detector. This is a single-note matching task. Unlike nearest-note Range Map scoring, cents here are relative to the **explicit target**: `1200 × log2(detected frequency / target frequency)`.

## Hold means accepted voiced time

Listen to the target, then begin the round and sing a comfortable hold. Scoring requires at least **three seconds of accepted voiced time**, not merely three seconds of wall-clock time. Gaps or rejected samples do not become correct notes. Microphone setup, noise, and reference bleed can affect detection; use headphones and check the round recording if a result looks unexpected.

The tool saves round audio for **Listen to this round**. These clips and round scores are separate from shared Controller A–D takes. The page analyzes locally; piano samples and app assets still need loading.

## Two numbers answer different questions

**Median cents** is the middle of the accepted cent samples, rounded to an integer in the result. A Matched round has absolute median at most **15 cents**. **Within ±15 cents** is the fraction of accepted cent samples in that interval. It is not the percentage of the entire elapsed attempt, and not a variance measure independent of the target.

| Illustration | What it can mean |
|---|---|
| Median −6¢, 45% within | Center near the target, with many samples outside the band |
| Median −18¢, 10% within | Offset from the target; the trace is needed to judge variation |
| Median −18¢, 90% within | Inconsistent: if most samples are within the band, their median is too |

These are mathematical illustrations, not observations of singers. Median alone can hide excursions on both sides of the target. The fraction alone does not describe the gaps, direction, or musical suitability of vibrato.

Plain-language result bands use absolute median **at most 12¢** for “in tune,” **at most 25¢** for “a bit flat/sharp,” then “flat/sharp.” Thus −14¢ can be Matched yet labeled “a bit flat.” The thresholds are app choices, not a validated exam or choir standard.

## Session score

The 0–100 summary combines **40% matched-round share**, **35% accuracy derived from mean absolute round median**, and **25% mean within-band share**. The accuracy component decreases with mean absolute median and reaches its floor by 25¢. It is a weighted app summary, not a percentage of correct melody notes or a general singing-ability score.

A high session score on comfortable single notes does not establish sight-reading ability on a new melody. A low fraction can come from off-center pitch, variation, detection problems, or more than one of these. The result cannot diagnose breathing, vowel choice, register, or hearing.

## Rounds and review

After scoring, **Next note** draws another target; there is no same-target retry button. **End session** shows the report and retains clips for review. **Practice again** clears the current session for a new one. There is no automatic five-round limit. A five-round attempt is an optional example, not a required dose.

Choose a span comfortable for you. Review the target, original clip, median, and fraction together. If you want to inspect one particular note, use [Virtual Piano](/virtual-piano/) and [Vocal Pitch Monitor](/vocal-pitch-monitor/) as a separate reference task. Those tools do not receive Sight Singing's round scores automatically.

Do not lower an octave solely because Mean |cents| exceeds 25, or treat 70% within as a safety threshold. Such cutoffs are not supported by the scoring code or a training study. Rest a hoarse or tired voice; [NIDCD voice care](https://www.nidcd.nih.gov/health/taking-care-your-voice) supports that advice, not a score-based exercise prescription.

## References

- [Cent](https://en.wikipedia.org/wiki/Cent_(music)) — logarithmic pitch interval.
- [YIN, de Cheveigné and Kawahara (2002)](https://doi.org/10.1121/1.1458024) — estimator family, not validation of this score.
- Scoring, voiced-time gate, and round lifecycle checked against `src/tools/sight_singing.rs` on December 4, 2026.
