---
title: "Import and Compare Vocal Takes A–D: Limits, Playheads, and Matching Conditions"
date: 25 September 2026
tags: ["Singing Recorder"]
excerpt: "Download a synthetic phrase with shifted onsets and a faster variant. Compare corresponding notes in A–D, retain independent playheads, and distinguish timing changes from evidence of a practice effect."
modified: 2026-12-04
---

[Singing Recorder](/singing-recorder/) keeps four fixed slots **A–D**. Each slot can contain a microphone recording, imported file, or explicitly saved processing result. Comparing original audio is a way to inspect a specific difference; it does not establish that a practice method caused lasting improvement.

## Record or import into a chosen slot

Open **Takes and backing** and choose an empty slot before capture. Recording into a filled selected slot replaces that slot. Use Upload to select a local file for the chosen slot and wait for decoding and analysis. The browser must support the file's codec; extension alone does not guarantee decoding. If needed, convert a copy into a supported PCM WAV or MP3 and keep the original separately.

Both import limits apply: **duration at most ten minutes and size at most 50 MiB** (52,428,800 bytes). Processing time depends on duration, device, browser, and file decoding. This guide does not promise the timing figures from the earlier upload article; those one-off figures had no retained reproducible benchmark harness.

For 16-bit mono PCM, ten minutes at 16 kHz uses about 18.31 MiB before the header and fits. At 44.1 kHz it uses about 50.47 MiB and exceeds the size limit. A compressed format is therefore not mandatory for every ten-minute import. These are calculated data sizes, not measured uploads.

Upload analysis uses the same autocorrelation pitch detector with 2,048-sample windows and fixed acceptance thresholds; spectrum is calculated separately by FFT. Moving the live **Pitch gate** slider afterward does not rerun or change that saved import history. Range Map sensitivity can filter how stored history is read. See the [import gate experiment](/blog/2026-10-20-upload-pitch-gate-reanalysis-test/).

## Independent slots and playheads

Selecting a slot restores that slot's source, analysis, and playback position. **Switching A to B does not align both to one common timestamp.** If the phrase begins at 12 seconds in A and 15 seconds in B, seek each to its corresponding phrase. Match the musical event rather than the numeric time alone.

Rename slots with useful labels such as `A original` and `B same phrase, new cue`. Use × to remove one take or Delete all to clear all take slots. Auto-Tune and Vocal Isolator previews do not overwrite a slot until you explicitly Save as Take; choose a separate slot to preserve the original.

<p class="mb-blog-image"><img src="/blog/assets/singing_recorder/takes_a_to_d_ab_compare_workflow.png" alt="Illustrated A and B take comparison workflow"></p>
<p align="center"><em>Set each playhead to the corresponding phrase. The slots retain their positions independently.</em></p>

## Make the comparison interpretable

Use the same phrase, melody/key, cue, microphone, gain, distance, and accompaniment settings when practical. Note any changed condition. If B has a different mic position, a brighter recording does not establish a vocal change.

A possible sequence is A baseline, B one deliberate change, C another attempt under the B condition. D can remain empty. Choose one listening question: the target pitch at a named word, the first consonant's position against the accompaniment, or audible noise at a specific moment. Listen to the same short section and write what you hear.

An example note is “B's consonant sounds closer to the drum than A's.” It does not yet establish that earlier breath preparation caused the difference. Repetition on the same day does not prove long-term learning or transfer to another song. If the difference is unclear, keep that uncertainty rather than assigning it to poor ability, fatigue, or a specific technique.

For pitch, compare with an explicit reference. SCORE grades accepted frames against nearby tempered notes and cannot decide the intended melody. A smoother line can be on the wrong note; octave errors and gaps can be detector limitations. For timing, distinguish a listening impression from a measured offset; this workflow supplies no automatic latency compensation or consonant-alignment measurement.

## Playback, backing, and exports

Use the progress bar and A↔B loop to repeat a section within one take; these loop markers are unrelated to slot names A and B. See [recorder controls](/blog/2026-05-06-singing-recorder/). Keep the backing cue consistent for new attempts. Voice only excludes the digitally routed backing, but the microphone can still capture speaker or headphone bleed. Mixed imports and mixed saved takes include accompaniment during reanalysis.

Download a filled slot as Original to retain its bytes, or convert to WAV, MP3, OGG, or M4A. See [export choices](/blog/2026-05-14-audio-export-format-singing/). The local IndexedDB cache is checked for an approximately 24-hour expiry from the last persistence timestamp; saves can renew it. Storage can be cleared or unavailable, so download audio you need to keep.

## Try a retained phrase with two different starting times

The following files are **synthetic C4–D4–E4–D4–C4 tones, not singing takes**. A and B contain the same phrase PCM bytes; B has two additional seconds of leading silence. C keeps the note sequence but shortens each tone. No practice improvement is claimed.

| File | First note starts | Second note starts | Each tone lasts | Comparison condition |
|---|---|---|---|---|
| [Take A WAV](/blog/assets/singing_recorder/alignment/take-a.wav) | 0.50 s | 1.25 s | 0.65 s | Baseline |
| [Take B WAV](/blog/assets/singing_recorder/alignment/take-b-delayed.wav) | 2.50 s | 3.25 s | 0.65 s | Same phrase; onset shifted by 2 s |
| [Take C WAV](/blog/assets/singing_recorder/alignment/take-c-faster.wav) | 0.50 s | 1.12 s | 0.52 s | Shorter tones; same 0.10 s gaps |

<audio controls preload="none" aria-label="Synthetic take A with half-second lead-in"><source src="/blog/assets/singing_recorder/alignment/take-a.wav" type="audio/wav"></audio>
<audio controls preload="none" aria-label="Identical synthetic phrase B with longer lead-in"><source src="/blog/assets/singing_recorder/alignment/take-b-delayed.wav" type="audio/wav"></audio>
<audio controls preload="none" aria-label="Synthetic phrase C with shorter tones"><source src="/blog/assets/singing_recorder/alignment/take-c-faster.wav" type="audio/wav"></audio>

Import A, B, and C into their corresponding empty slots. Select A and set its take progress bar near 0.50 s; select B and set its bar near 2.50 s. Those positions identify the same musical onset. Comparing both at 0.50 s would compare A's first note with B's silence. If you choose the second note instead, use 1.25 s in A and 3.25 s in B.

Switching slots preserves their individual playheads; it does not convert A's 0.50 s into B's equivalent musical moment. In the actual browser check, A and B restored their separately chosen positions to within the progress bar's millisecond-scale step. [Browser observations](/blog/assets/singing_recorder/alignment/browser-results.json) record the requested and restored values. Playback or further seeking naturally changes that slot's position.

C demonstrates a different comparison problem. Aligning its first note with A does not align every later note: C's second note is 0.13 s earlier, and its last note begins 0.52 s earlier. There is no automatic tempo matching here. Decide whether you are comparing corresponding notes or timing; do not explain this generated timing change as better singing.

<p class="mb-blog-image"><img src="/blog/assets/singing_recorder/alignment/three-slots-browser.png" alt="Actual Singing Recorder browser session with synthetic comparison files in slots A, B, and C"></p>
<p align="center"><em>Chromium/Linux, December 4, 2026: three actual file imports. The event times in the table come from the generated files; the retained browser record checks independent slot selection and playhead restoration.</em></p>

[File hashes and exact note-event times](/blog/assets/singing_recorder/alignment/inputs.json) make the comparison repeatable. For real takes, add microphone distance, gain, vowel, key, backing, and analysis settings beside the filename. Those conditions help interpret an audible difference; matching a timestamp alone cannot establish why it occurred.

## Practice and evidence

This is an optional comparison workflow, not a required number of rounds or minutes. Rest a hoarse or tired voice rather than filling more slots. The [NIDCD guidance](https://www.nidcd.nih.gov/health/taking-care-your-voice) supports that voice-care advice; it does not validate a two-minute rest or an A/B recording dose.

The [self-recording research review](/blog/2026-12-01-self-recording-singing-accuracy-research/) separates self-evaluation findings from limited visual-feedback training evidence. It does not support promising rapid improvement merely from daily playback. A useful saved result is a clearly located observation and its conditions, even when no improvement can be established.

## References

- [IndexedDB](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API) — local browser storage.
- [NIDCD voice care](https://www.nidcd.nih.gov/health/taking-care-your-voice) — resting hoarse or tired voices.
- Import limits, fixed upload analysis, and slot restoration checked against `src/main.rs` and Controller implementation on December 4, 2026. The linked gate and export experiments document narrower reproducible tests.
