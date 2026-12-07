---
title: "Does Self-Recording Improve Singing Accuracy? What Three Studies Actually Show"
date: 1 December 2026
tags: ["Singing Recorder", "Vocal Pitch Monitor"]
excerpt: "Recording your singing gives you something to review, but does listening back improve pitch accuracy? Compare three studies on self-evaluation and pitch feedback, reproduce the difference between target-note and nearest-note errors, and try a focused take-comparison routine."
modified: 2026-12-04
---

**Recording your singing gives you evidence to review. Listening back alone does not establish that your pitch accuracy will improve.** Three studies help explain what to listen for, when visual feedback can help, and why a reassuring pitch readout may still describe the wrong note.

[Singing Recorder](/singing-recorder/) lets you keep and switch between recordings in four take slots, A–D. [Vocal Pitch Monitor](/vocal-pitch-monitor/) adds a pitch trace for inspecting how a note moves. Neither tool reads your score to identify the intended melody or establishes the long-term effectiveness of a practice method. A better-looking number still needs to be checked against the note you meant to sing.

This article reviews research rather than reporting a new vocal experiment or a personal practice log. One study examines singers' judgments of their own recordings, another compares acoustic analysis with expert judgments, and a third tests feedback during single-note matching. The practice routine below is an editorial suggestion informed by these findings; the studies did not test that routine or MusicalBoard.

## Three studies, three different questions

A recording can be material for evaluation, or it can be part of feedback during practice. Those roles are easy to confuse. A study that uses recordings to measure accuracy does not necessarily test whether recording helps someone learn.

| Study | Question tested | Evidence consulted for this article |
|---|---|---|
| Larrouy-Maestri and colleagues, 2023 issue; online publication in 2021 | How accurately do trained singers judge their own recorded performances? | Public abstract: participants, methods, and reported findings; subscription full text not consulted |
| Larrouy-Maestri and colleagues, 2013 | How closely do acoustic measurements agree with experts' judgments of recorded singing? | Full paper available through HAL |
| Blanco, Tassani, and Ramirez, 2021 | How do visual and auditory feedback affect single-note pitch matching? | Open full text: methods, results, and discussion |

Sources were checked on December 1, 2026. The downloadable [research evidence notes](/blog/assets/singing_recorder/research-review/source-notes.md) record citations, evidence access, supported claims, and limitations. The first study is discussed only to the extent supported by its public abstract. This is a narrative review of three selected papers, not a systematic review or a pooled estimate of training effectiveness.

## Hearing your own recording does not guarantee accurate self-evaluation

**“Are You Your Own Best Judge? On the Self-Evaluation of Singing”** asked 18 highly trained soprano singers to evaluate peers' performances and their own previously recorded performances using pairwise comparisons. A statistical model derived from their judgments of peers provided a reference for assessing their self-evaluations. The [paper's DOI page and abstract](https://doi.org/10.1016/j.jvoice.2021.03.028) describe the method and findings.

The abstract reports that participants were inaccurate when evaluating themselves: most overestimated the pitch accuracy of their own performances. The researchers also observed a relationship between singing proficiency and self-evaluation ability, with different participant profiles. Expertise did not automatically make these singers reliable judges of their own recordings.

This was not a trial comparing beginners who recorded daily with beginners who did not. It does not show that self-recording is ineffective, or that every beginner overestimates their singing. Its sample was 18 trained sopranos, and the abstract does not provide enough detail to discuss all evaluation conditions or individual effect sizes.

For home practice, a useful response is to narrow the listening question. Instead of “Was my singing good?”, ask “Did the end of the second held note fall below its starting pitch?” Write your impression of Take A before listening to Take B, then answer the same question for both. Notice whether a preferred tone or louder recording is influencing your pitch judgment. If the difference remains unclear, play the short section to a teacher or another listener and ask specifically about pitch. That is a way to check your judgment, not an intervention whose effectiveness this study established.

## Expert judgments tracked relationships within the melody

The 2013 paper **“The Evaluation of Singing Voice Accuracy: A Comparison Between Subjective and Objective Methods”** analyzed recordings of 166 untrained singers performing “Happy Birthday.” Acoustic measures included deviations in pitch intervals, errors in the melody's direction, and changes in tonal center. Separately, 18 experts in singing or music rated overall pitch accuracy. The [open paper PDF](https://hal.science/hal-02446732/document) describes the participants and analysis.

The full acoustic model explained **81% of the variance in the judges' scores**. Interval deviations and changes in tonal center were associated with those ratings. This does not mean that 81% of singers sang accurately, or that an app achieved 81% grading accuracy. It describes how much of the differences between expert ratings the model explained within this recording dataset.

The reference matters. Starting a familiar song a semitone lower and maintaining that key is different from gradually drifting into another key halfway through. Treating every note as wrong because the first note differed from the original recording can obscure the relationships within the melody. The researchers examined those relationships rather than only measuring how close each moment was to the nearest piano note.

This study also did not test improvement from recording practice. It compared assessment methods for one song, not a universal scoring formula for every style or vocal technique. For a ballad phrase, it suggests a useful listening question alongside “Was each note steady?”: **“Did I move by the intended interval?”** Two individually steady notes can still have the wrong distance between them.

## Target-aware visual feedback helped in a specific pitch-matching task

Blanco and colleagues' 2021 paper, **“Effects of Visual and Auditory Feedback in Violin and Singing Voice Pitch Matching Tasks,”** compared three groups of participants without prior musical experience, using both violin and voice. The abstract reports 47 novice participants and 15 expert violinists for comparison. The methods describe screening and outlier exclusions, so those headline counts should not be treated as the sample size for every analysis. The [open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8297736/) explains the procedure.

One group received visual feedback showing the produced pitch against an explicit target. Another received additional target sounds with a timbre similar to the instrument being used—voice or violin. The control group could hear the reference synthesized sound again without those additional aids. Participants matched five pure-tone targets, with octaves adjusted to fit their vocal ranges.

Both experimental groups improved after receiving help. However, only the visual-feedback group retained significant improvement in the final transfer phase in both modalities. **Transfer used the same five notes in a different order.** It did not test a new song or a new pitch range. Blocks were separated by short rests, so this finding does not establish retention weeks later.

The visual aid did more than show a moving line: it showed where the intended note was. The researchers also manually inspected extracted pitch, calculated errors relative to the target, and adjusted large octave discrepancies during analysis. Those conditions differ from reading an automatic browser display without checking what it detected.

The experiment therefore cannot be used as direct evidence that listening back to your own recordings improves accuracy. Real-time target feedback and playback after singing are different interventions. It does motivate a practical question: after trying a note with a reference and visible feedback, can you reproduce it without watching the screen? Treat that as something to investigate in your practice, rather than a guaranteed outcome.

## Why Vocal Pitch Monitor can show zero cents for the wrong note

A semitone contains 100 cents. For a known target frequency, signed pitch error can be calculated as:

`target error = 1200 × log₂(produced frequency / target frequency)`

The current Vocal Pitch Monitor cents calculation instead compares the detected frequency with the **nearest equal-tempered note**. It does not take the note currently required by your score as its target. Its take-summary `within ±20¢` percentage describes eligible detected time near the closest tempered notes, not the percentage of a song sung on its intended notes.

Consider three assigned frequencies with A4, 440 Hz, as the intended target. These are calculation inputs, not measurements of a person or results from analyzing a WAV.

| Assigned input | Frequency | Error relative to target A4 | Error relative to nearest note |
|---|---:|---:|---:|
| Correct A4 | 440.000 Hz | 0 cents | 0 cents |
| B4, a different note | Approximately 493.883 Hz | +200 cents | 0 cents |
| A slightly flat A4 | Approximately 432.441 Hz | −30 cents | −30 cents |

<!-- Image: compare target-A4 error and nearest-note error for three assigned frequencies. This is a calculation illustration, not a paper dataset or a singer's results. -->
<p class="mb-blog-image">
  <img src="/blog/assets/singing_recorder/research-review/target-vs-nearest-note.png" alt="Assigned-frequency comparison showing B4 at plus 200 cents relative to target A4 but zero cents relative to its nearest equal-tempered note">
</p>
<p align="center"><em>A steady B4 is still the wrong note when the target is A4. These bars show assigned-frequency calculations, not recordings or research participants' results.</em></p>

The second input is two semitones above the target yet exactly centered on its nearest note. A take-summary percentage alone therefore cannot establish that you sang the intended melody. Check the **note names and movement** against your reference, and listen to the original audio. Deliberate slides and vibrato also need musical context; minimizing a number is not enough to judge them.

For this illustration, we extracted the current cents function from the repository unchanged, executed it in Rust, and compared its output with independent Python formulas. Download the [input CSV](/blog/assets/singing_recorder/research-review/frequency-inputs.csv), [results CSV](/blog/assets/singing_recorder/research-review/reference-results.csv), and [verification JSON with the source-function hash](/blog/assets/singing_recorder/research-review/reference-results.json). This reproduces the calculation distinction, not microphone detection accuracy or the studies' training effects.

## Practicing with MusicalBoard: reference, compare, then retry without watching

Choose one short phrase in a comfortable range: perhaps a held chorus note that drifts, or two notes whose interval keeps shrinking. The sequence below is a suggested workflow, not a treatment tested in the three papers.

1. **Choose the target and one listening question.** Use [Virtual Piano](/virtual-piano/) to check the first and next notes. Keep the key and tempo fixed if you use backing. Write something specific, such as “Does the end of the second note drop?”
2. **Record into empty slot A.** Open `Takes and backing` in Singing Recorder and select empty A. Sing normally, listen to the original, and write one sentence about what you heard.
3. **Check the evidence.** Review the same section in Vocal Pitch Monitor for note names and movement. Record Low–High and Pitch gate, and keep them consistent. If the trace disappears or jumps an octave, check whether it represents the performance or a detection problem.
4. **Change one action in empty slot B.** Listen to the reference again or connect the two notes more slowly. Set each take's playhead to the corresponding phrase before switching between A and B. Slots retain separate playback positions; they do not automatically align the same phrase.
5. **Record C without watching the graph.** Check whether the change is repeatable. A further check the next day can help you distinguish an immediate retry from a result that persists. That next-day check is our suggestion, not a long-term follow-up reported in these papers.

Keep the listening question alongside any numbers. “B scored better” is less useful than “I checked the target E4; the ending sounded flatter in A than B, but dropped again in C.” That sentence illustrates a recording format, not an actual participant's experience. The downloadable [blank comparison worksheet](/blog/assets/singing_recorder/research-review/practice-log-template.csv) contains no invented results.

Keep microphone distance, vowel, and backing conditions similar. Use the original voice recording when evaluating your performance; a file corrected with Auto-Tune cannot establish an improvement in unprocessed singing. Quiet sections may be excluded from analysis, making the remaining percentage look better. The [quiet-input pitch-trace experiment](/blog/2026-10-28-quiet-pitch-detection-level-ladder-test/) explains that limitation, while the [take-comparison guide](/blog/2026-09-25-takes-a-d-compare-vocal-sessions-browser/) covers listening to matching sections in more detail.

Download recordings you want to keep. Browser take storage does not provide permanent archival storage or synchronization between devices. Selecting empty slots preserves your comparison reference; recording or importing into an occupied selected slot can replace it.

## Use the recording to leave a question for the next attempt

The three studies establish different things: trained singers could overestimate their own recorded accuracy; interval deviations and tonal-center changes were related to expert judgments; and target-aware visual feedback helped in a short single-note task after the aid was removed. Together, they do not establish that daily self-recording improves everyone's singing accuracy.

A recording still leaves you a sound against which to check your judgment. Choose a reference, compare the same phrase under similar conditions, and keep the result of a retry without visual help. That gives you a more specific next question than a general impression of improvement. If you remain unsure, bring the original recording and the intended phrase to another listener or teacher.

## References and calculation reproduction

- Larrouy-Maestri, P., Wang, X., Vairo Nunes, R., & Poeppel, D. **Are You Your Own Best Judge? On the Self-Evaluation of Singing.** *Journal of Voice*, 2023; first published online in 2021. DOI: [10.1016/j.jvoice.2021.03.028](https://doi.org/10.1016/j.jvoice.2021.03.028). Only the public abstract was consulted for this article.
- Larrouy-Maestri, P., Lévêque, Y., Schön, D., Giovanni, A., & Morsomme, D. **The Evaluation of Singing Voice Accuracy: A Comparison Between Subjective and Objective Methods.** *Journal of Voice*, 27(2), 259.e1–259.e5, 2013. DOI: [10.1016/j.jvoice.2012.11.003](https://doi.org/10.1016/j.jvoice.2012.11.003). [Full text through HAL](https://hal.science/hal-02446732/document).
- Blanco, A. D., Tassani, S., & Ramirez, R. **Effects of Visual and Auditory Feedback in Violin and Singing Voice Pitch Matching Tasks.** *Frontiers in Psychology*, 12, 684693, 2021. DOI: [10.3389/fpsyg.2021.684693](https://doi.org/10.3389/fpsyg.2021.684693). [Open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8297736/).

To regenerate the frequency examples in a checkout, run `python3 scripts/make_self_recording_reference_examples.py`. It requires Matplotlib and Rust. A [generator copy](/blog/assets/singing_recorder/research-review/make_self_recording_reference_examples.py) can be placed in the checkout's `scripts` directory. To reproduce just the numbers without plotting, save the [standalone Rust source](/blog/assets/singing_recorder/research-review/reference-reproduction.rs) and input CSV in the same directory, then run:

```bash
rustc --edition=2021 -O reference-reproduction.rs -o reference-example
./reference-example frequency-inputs.csv
```

The generator extracts the function from your checkout, so later code changes may change the results. The supplied JSON hash identifies the calculation used here. The papers' participant data are not redistributed; the assigned-frequency illustration and blank worksheet are separate from those datasets.
