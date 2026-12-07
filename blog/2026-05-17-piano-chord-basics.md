---
title: "Piano Chord Formulas: Triads, Sevenths, Symbols, and Inversions"
date: 17 May 2026
tags: ["Virtual Piano"]
excerpt: "Build common chords from semitone formulas, identify their bass notes, and store simultaneous note sets in Virtual Piano without treating chord symbols as the complete melody."
modified: 2026-12-04
---

Chord symbols such as Am, Cmaj7, and G7 describe harmony rather than a complete arrangement. Here, a **dyad** is two pitches and a **triad** is a three-note chord. Terminology for two-note chords varies. The following common tertian formulas use semitones above a root in equal temperament; they do not cover every chord or tuning system.

## Build common note sets

| Quality | Semitones above root | Example |
|---|---|---|
| Major triad | 0, 4, 7 | C: C–E–G |
| Minor triad | 0, 3, 7 | Am: A–C–E |
| Diminished triad | 0, 3, 6 | Bdim: B–D–F |
| Augmented triad | 0, 4, 8 | Caug: C–E–G♯ |
| Major seventh | 0, 4, 7, 11 | Cmaj7: C–E–G–B |
| Minor seventh | 0, 3, 7, 10 | Am7: A–C–E–G |
| Dominant seventh | 0, 4, 7, 10 | G7: G–B–D–F |

Count from each chord's own root. D major is D–F♯–A, not the all-white-key D–F–A. F♯ minor is F♯–A–C♯; B♭ major is B♭–D–F. Spelling reflects scale degrees even if the piano uses a sharp label for an enharmonic equivalent.

<p class="mb-blog-image"><img src="/blog/assets/virtual_piano/c_major_chord.png" alt="C major notes C, E, G on the piano"></p>
<p align="center"><em>C major uses the root plus four and seven semitones.</em></p>

Descriptions such as bright, dark, tense, or warm are listening associations, not universal emotional effects. Voicing, register, rhythm, style, and context alter the impression. G7 often resolves to C in C-major tonal harmony; it does not always have to do so.

<p class="mb-blog-image"><img src="/blog/assets/virtual_piano/seventh_chords.png" alt="Cmaj7, Am7, and G7 note sets"></p>
<p align="center"><em>These examples distinguish major, minor, and dominant seventh formulas.</em></p>

## Read the symbol

An uppercase letter names the root; ♯ raises it and ♭ lowers it by a semitone. In these common symbols, no suffix means a major triad; `m` or `min` means minor; `maj7` means major seventh; `m7` means minor seventh; bare `7` means dominant seventh. `dim` / ° and `aug` / + name diminished and augmented triads.

These conventions are a starting point. Suspended, added-note, extended, altered, and omitted-note symbols require more information. A chart alone does not specify every melody note, rhythmic event, or voicing.

## Inversions change the lowest chord tone

| C-major position | Example from low to high | Slash symbol |
|---|---|---|
| Root | C4–E4–G4 | C |
| First inversion | E4–G4–C5 | C/E |
| Second inversion | G3–C4–E4 | C/G |

The pitch classes remain C, E, and G. An inversion specifies which chord tone is lowest; a slash bass can also name a non-chord tone. Whether an inversion makes a bass line smoother depends on the neighboring chords and chosen octaves. It is not automatically smoother in every progression.

## Enter the notes in Virtual Piano

Open [Virtual Piano](/virtual-piano/), select **Edit**, choose a slot, and toggle the notes. Return to **Play** and press the slot to hear them together. Ten slots are available; in keyboard mode `1`–`9` and `0` trigger them. A slot plays simultaneous samples. To compare a block chord with an arpeggio, play its individual keys in sequence yourself.

For an inversion comparison, store the three octave-specific examples above. For a progression, store C, G, Am, and F as one possible I–V–vi–IV sequence in C major. Dm7–G7–Cmaj7 is a ii–V–I example. These are harmonic illustrations, not measured training interventions.

<p class="mb-blog-image"><img src="/blog/assets/virtual_piano/chord_slot_example.png" alt="Example stored chord slots"></p>
<p align="center"><em>A filled slot recalls a simultaneous note set; it does not sequence a progression automatically.</em></p>

If singing over a chord, identify the intended melody note from the score or reference. A note can be an intentional non-chord tone. A nearest-semitone score cannot decide whether it belongs in the melody. Use headphones to reduce piano bleed into the microphone, and listen to the original attempt as well as viewing an estimated pitch.

## References

- [Triad](https://en.wikipedia.org/wiki/Triad_(music)) and [seventh chord](https://en.wikipedia.org/wiki/Seventh_chord) — conventional formulas.
- [Musicnotes chord introduction](https://www.musicnotes.com/blog/how-to-play-chords-on-the-piano-beginners-guide/) — pedagogical examples, not evidence of a particular training effect.
- Slot playback checked against `src/tools/piano.rs` on December 4, 2026.
