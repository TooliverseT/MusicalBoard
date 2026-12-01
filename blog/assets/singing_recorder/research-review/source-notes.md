# C1 research evidence notes

Prepared 2026-12-01 for `2026-12-01-self-recording-singing-accuracy-research`.
These are original editorial summaries, not copies of the papers or participant data.
The article is a narrative review of three selected studies, not a systematic review
or an experiment validating MusicalBoard. No personal practice results are claimed.

## 1. Self-evaluation of recorded singing

- Authors: Larrouy-Maestri P, Wang X, Vairo Nunes R, Poeppel D.
- Title: Are You Your Own Best Judge? On the Self-Evaluation of Singing.
- Journal: Journal of Voice; issue year 2023, first online publication 2021-05-16.
- DOI: https://doi.org/10.1016/j.jvoice.2021.03.028
- PMID: 34011458.
- Evidence accessed: publicly indexed abstract via Europe PMC core API only.
- API: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A34011458%20AND%20SRC%3AMED&format=json&resultType=core
- Design reported in abstract: 18 highly trained sopranos compared their own
  previously recorded performances and peer performances in pairwise judgments.
  A model based on peer judgments provided a reference for self-evaluation.
- Result reported in abstract: self-evaluations were inaccurate; most participants
  overestimated their own pitch accuracy. Proficiency and self-evaluation ability
  were related, with different participant profiles.
- Supported article claim: access to a recording does not guarantee accurate
  self-judgment, even in the trained sample studied.
- Limits: no full-text verification of individual effect sizes or all procedures;
  no beginner training trial; no proof for or against recording-based improvement.

## 2. Acoustic measures and expert judgments

- Authors: Pauline Larrouy-Maestri, Yohana Lévêque, Daniele Schön,
  Antoine Giovanni, Dominique Morsomme.
- Title: The Evaluation of Singing Voice Accuracy: A Comparison Between
  Subjective and Objective Methods.
- Journal: Journal of Voice, 27(2), 259.e1–259.e5 (2013).
- DOI: https://doi.org/10.1016/j.jvoice.2012.11.003
- PMID: 23280380.
- Full text accessed: https://hal.science/hal-02446732/document (PDF).
- Locations: Summary; Methods (Subjects; Acoustic measurements; Judge's rating);
  Results (Multiple regression analysis and table); Discussion.
- Design: 166 untrained singers' Happy Birthday recordings; 18 expert judges;
  acoustic measures of interval deviations, contour errors, and tonality changes.
- Result: the full regression model explained 81% of variation in judges' scores;
  interval deviations and tonality changes were significant predictors.
- Supported article claim: melody-relative measures can correspond closely to
  expert pitch judgments in this dataset. A nearest-note metric alone does not
  reproduce this assessment.
- Limits: R-squared is neither singer success rate nor app accuracy; evaluation
  comparison is not a causal recording-practice intervention; one song/sample.

## 3. Target-aware visual and auditory feedback

- Authors: Angel David Blanco, Simone Tassani, Rafael Ramirez.
- Title: Effects of Visual and Auditory Feedback in Violin and Singing Voice
  Pitch Matching Tasks.
- Journal: Frontiers in Psychology, 12, 684693 (2021).
- DOI: https://doi.org/10.3389/fpsyg.2021.684693
- PMCID: PMC8297736; PMID: 34305739.
- Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8297736/
- Machine-readable full text read:
  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8297736/fullTextXML
- Locations: Abstract; Methods 2.1–2.4.1; Results; Discussion; Conclusions.
- Design: abstract reports 47 novices in three groups (visual feedback plus
  knowledge of results; matched-timbre auditory aid; control), and 15 violin
  experts. Methods report screening/exclusions, including later outlier removal;
  do not treat headline enrollment counts as every analysis's sample size.
- Procedure: five pure-tone targets, Baseline, Acquisition pre-Aid/Aid/post-Aid,
  then Transfer using the same notes in a randomized order. Five-minute rests
  separate blocks. The target was explicitly shown in the visual condition.
- Analysis: Tony/pYIN pitch extraction with manual inspection; errors relative
  to the intended target; octave adjustment outside +/-600 cents; correct-note
  criterion less than 50 cents. These differ from MusicalBoard's nearest-note
  cents and +/-20-cent take-summary band.
- Result: both experimental groups improved after aid; only the visual group
  retained significant improvement in Transfer in both modalities.
- Limits: short laboratory single-note task, not song learning or long-term
  retention; same notes at Transfer, not new pitches; not self-recording playback;
  not a test of MusicalBoard. The practice routine and next-day check in the
  article are editorial suggestions, not experimentally validated treatments.

## Independent calculation evidence and product cross-check

- `frequency-inputs.csv`: three assigned frequencies, target A4=440 Hz.
- `reference-reproduction.rs`: unchanged `cents_from_freq_f64` extracted from
  `src/tools/pitch_plot.rs` plus a small input/output wrapper.
- `reference-results.csv` / `.json`: Rust outputs, Python cross-check, compiler
  version, and source-function SHA-256. No audio or participant measurements.
- `target-vs-nearest-note.png`: plot of those calculations; not a research figure.
- `practice-log-template.csv`: blank user worksheet, not a practice log or C2 data.
- Product text cross-checked against `src/tools/pitch_plot.rs`:
  `cents_from_freq_f64`, `compute_pitch_session_summary`, and detail help.
  Cents refer to the nearest tempered note; summary percentage is over eligible
  detected time. The tool does not know a score's intended melody.
- Recorder cross-check: `src/tools/pitch_controls.rs` help and `src/site_pages.rs`
  privacy text. Four slots, independent playheads, overwrite confirmation,
  browser-local storage and expiring restoration; download retained originals.
- External-link verification results and bibliographic response fingerprints are
  in `source-verification.json`. Paper PDFs/full XML are not redistributed here.
