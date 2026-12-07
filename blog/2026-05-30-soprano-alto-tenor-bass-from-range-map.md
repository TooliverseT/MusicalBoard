---
title: "Soprano, Alto, Tenor, or Bass: What a Range-Based VOICE Hint Can Tell You"
date: 30 May 2026
tags: ["Vocal Range Test"]
excerpt: "Distinguish choir parts from voice classification, inspect the app’s fixed reference bands and overlap rule, and understand why RANGE, color, and a repeated label cannot identify fach or gender."
modified: 2026-12-04
---

Soprano, alto, tenor, and bass name familiar choir parts; classical voice classification also uses categories such as mezzo-soprano and baritone. Their ranges overlap. **The VOICE chip in [Vocal Range Test](/vocal-range-test/) is a fixed-band overlap hint, not a voice-type assessment.**

## Choir part, range, and classification

A choir part describes a line assigned within an arrangement. Contralto describes a voice category; an alto choir part and a contralto classification are not interchangeable. A part may be sung by people with different timbres and ranges. Gender cannot be inferred from a sung span.

Range endpoints are only one aspect of classification. Tessitura, timbre, register behavior, and the musical demands matter too. [SingWise's glossary](https://www.singwise.com/articles/understanding-vocal-range-vocal-registers-and-voice-type-a-glossary-of-vocal-terms) provides pedagogical background; it is not a validation study of this app. Ask a teacher or choir director about repertoire or part assignments using original recordings and how the passages feel.

## The app's six reference bands

These are **implementation reference bands**, expressed in the site's note notation. They are not universal usable ranges, not the same as every introductory range chart, and not the score's required tessitura.

| Label used by the app | MIDI endpoints | Note endpoints |
|---|---|---|
| Bass | 40–64 | E2–E4 |
| Baritone | 43–67 | G2–G4 |
| Tenor | 47–71 | B2–B4 |
| Alto | 52–76 | E3–E5 |
| Mezzo-Soprano | 55–79 | G3–G5 |
| Soprano | 60–84 | C4–C6 |

The often-quoted introductory baritone span A2–A4 differs from the app's G2–G4 band. That is one reason not to read the hint as a classification. [Musicnotes' range introduction](https://www.musicnotes.com/blog/determine-vocal-range/) is an example of a pedagogical chart, not the source of a universal cutoff.

VOICE computes inclusive semitone overlap: `max(0, min(observed high, band high) − max(observed low, band low) + 1)`. It picks the largest overlap. Ties keep the first matching band in the table. It does not examine color, Coverage, timbre, or effort.

## Read RANGE first

RANGE is a filtered sustained span from accepted history. Signal strength, nearest-note score, continuous voicing, accumulated time, and edge cleanup affect whether a note reaches its endpoints. A forced note can still qualify if it passes the gates; a comfortable but weak or brief note can fail them.

For A3–D5, Alto and Mezzo-Soprano both cover all observed semitones; Alto comes first, so it wins that tie. This is a calculation illustration, not a singer's assessment. Changing one endpoint can change overlap and the hint without any physiological voice-type change.

<p class="mb-blog-image"><img src="/blog/assets/vocal_range_test/vocal_range_test.png" alt="Vocal Range Test with sustained span and VOICE hint"></p>
<p align="center"><em>VOICE compares a filtered RANGE with fixed bands. The chip does not identify register, gender, or a choir assignment.</em></p>

## A useful way to document the result

Try only comfortable short notes relevant to your task, with a piano reference and original recording. Label which register you used, note RANGE and the analysis settings, and write how the phrase felt. You do not need to sing to exhaustion or include a speaking-to-belting maximum window.

Compare the same task on another day if useful. A repeated label means the same overlap rule returned the same hint; it does not confirm a classification. A dark green area means accepted frames near tempered notes and relative dwell time, not measured tessitura or a safe transposition rule. See [readout definitions](/blog/2026-05-15-vocal-range-map-session-score/).

If a label differs from your usual part, check the detected endpoints and original sound before interpreting it. A detector can make an octave error, and a limited exercise may visit only part of your range. For repertoire, test how the actual phrases sit rather than trusting the chip. The [comfortable-mapping guide](/blog/2026-05-02-vocal-range/) describes that narrower task.

## References

- [Voice type](https://en.wikipedia.org/wiki/Voice_type) — terminology and classification factors.
- [SingWise vocal-range/register glossary](https://www.singwise.com/articles/understanding-vocal-range-vocal-registers-and-voice-type-a-glossary-of-vocal-terms) — pedagogical context.
- [Musicnotes range introduction](https://www.musicnotes.com/blog/determine-vocal-range/) — an example introductory chart.
- Fixed bands and overlap calculation checked against `VOICE_REFS` and `classify_voice` in `src/tools/range_gauge.rs` on December 4, 2026.
