---
title: "Time Signatures: Simple Beats, Compound Grouping, and This Metronome’s Clicks"
date: 11 May 2026
tags: ["Online Metronome"]
excerpt: "Read 2/4, 3/4, 4/4, 6/8, 9/8, and 12/8; distinguish note counts from felt beats; and convert compound tempo markings to MusicalBoard’s ungrouped click slots."
modified: 2026-12-04
---

A time signature gives a measure's notated duration and its usual grouping. The lower number identifies a note value (4 for quarters, 8 for eighths), while the upper counts those units. **The upper number does not always equal the number of felt beats.** Compound 6/8 usually contains two dotted-quarter beats, each divided into three eighths.

## Compare simple and compound meters

| Meter | Units per bar | Conventional felt beats | Typical beat subdivision |
|---|---|---|---|
| 2/4 | 2 quarters | 2 quarter beats | 2 parts |
| 3/4 | 3 quarters | 3 quarter beats | 2 parts |
| 4/4 | 4 quarters | 4 quarter beats | 2 parts |
| 6/8 | 6 eighths | 2 dotted-quarter beats | 3 parts |
| 9/8 | 9 eighths | 3 dotted-quarter beats | 3 parts |
| 12/8 | 12 eighths | 4 dotted-quarter beats | 3 parts |

These are conventional groupings, not universal performance rules. Some music uses different subdivisions or additive groupings. Meter does not dictate emotion, require accents on every strong position, or force the melodic phrase to begin on beat one.

## Why 3/4 and 6/8 differ

Both can contain six eighth notes, but 3/4 usually groups them **2+2+2**, while 6/8 groups them **3+3**. Count “one-and two-and three-and” for the first and “one-and-a two-and-a” for the second. Compare the score's grouping and accompaniment rather than inferring meter only from how far you can count.

<p class="mb-blog-image"><img src="/blog/assets/metronome/time_signature_6_8.png" alt="Six eighth notes grouped three plus three in 6/8"></p>
<p align="center"><em>Six notated eighths can form two felt dotted-quarter beats. Note count and felt beat count are different.</em></p>

A repeating drum pattern or a song title is not enough to establish the meter of every arrangement. Check the particular score or recording. The earlier version's unverified song examples have been removed so they do not substitute for that check.

## What MusicalBoard actually clicks

[Online Metronome](/online-metronome/) supports the six meters above. Internally, it uses the numerator as the number of slots per bar. With Subdivide Off, 4/4 has four clicks, 6/8 six, 9/8 nine, and 12/8 twelve. It does not automatically accent each dotted-quarter group.

With Accent on, only the first slot is the accented downbeat. Other slot starts use the regular tier; clicks added by subdivision use a quieter tier. With Accent off, the first slot uses the regular tier too. Subdivide ×2, ×3, or ×4 divides **each slot** into two, three, or four equal clicks.

<p class="mb-blog-image"><img src="/blog/assets/metronome/metronome_6_8_subdivision.png" alt="Metronome with 6/8 and subdivision times two selected"></p>
<p align="center"><em>In this tool, 6/8 with Off gives six clicks per bar; ×2 gives twelve. Grouping into two large beats remains a listening/counting task.</em></p>

## Convert the score's tempo

If a 6/8 score says dotted-quarter = 60, its eighth-note rate is 180 per minute. Select 6/8 and **180 BPM** with Subdivide Off here. That produces six clicks in two seconds, matching the bar's duration. If the score already gives eighth-note = 180, use 180 directly. The same beat-unit conversion applies to conventional 9/8 and 12/8.

This tool's range stops at 300 BPM. A desired eighth-note rate above 300 cannot be entered directly in those modes. Do not silently treat a lower number as equivalent; choose another reference strategy and record its beat unit.

Changing the key of a song does not itself change its meter. A new arrangement can change either independently. For setting rate, see [BPM and beat units](/blog/2026-05-08-bpm/); for estimating a pulse, see [tap tempo](/blog/2026-05-13-find-bpm-tap-tempo/).

## References

- [Simple and compound meter, musictheory.net](https://www.musictheory.net/lessons/15).
- [Time signatures, Music Theory Academy](https://www.musictheoryacademy.com/understanding-music/time-signatures/).
- [Time signature](https://en.wikipedia.org/wiki/Time_signature) — conventional and alternative grouping.
