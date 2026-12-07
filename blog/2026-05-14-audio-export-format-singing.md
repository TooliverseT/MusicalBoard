---
title: "Original, WAV, MP3, OGG, or M4A: What Recorder Exports Preserve"
date: 14 May 2026
tags: ["Singing Recorder"]
excerpt: "Choose unchanged source bytes or a locally converted file. Compare calculated sizes and avoid treating a WAV conversion as recovery of information lost during capture."
modified: 2026-12-04
---

Open Download in [Singing Recorder](/singing-recorder/), select a filled A–D slot, and choose a format. **Original preserves the selected slot's source bytes.** The conversion options decode that source and encode a new file locally. Converting a lossy source to WAV does not recover discarded information or undo capture processing.

## The options in this app

| Option | What it does | Useful choice when |
|---|---|---|
| Original | Downloads retained source bytes with the matching container extension | You want the unchanged capture or import |
| WAV | Encodes decoded audio as 16-bit PCM mono | An editor needs PCM, or you want to avoid another lossy encode |
| MP3 | Locally encodes mono at about 192 kbps | The recipient's player supports MP3 |
| OGG | Locally encodes Vorbis audio | Your target software supports this container/codec |
| M4A | Locally encodes AAC-LC at about 128 kbps for mono export | Your target software supports M4A/AAC |

The site offers these settings, not a bitrate selector. A filename extension names a container, not all its properties: WAV can hold other encodings generally, while this app specifically writes PCM. M4A generally supports several audio encodings; this exporter uses AAC-LC.

Microphone recording uses MediaRecorder. Its supported container depends on the browser: it can be WebM/Opus or MP4/AAC, for example. Original is not a universal WebM export. Retaining source bytes is also different from preserving raw air pressure: device processing and encoding may already have affected capture.

<p class="mb-blog-image"><img src="/blog/assets/singing_recorder/singing_recorder_download_formats.png" alt="Earlier recorder export menu with WebM and conversion choices"></p>
<p align="center"><em>This older screenshot labels the source option WebM. The current menu says Original and preserves the actual source container.</em></p>

## File size: calculated examples

PCM data size is `seconds × sample rate × channels × bytes per sample`, plus a small header. One minute of 44.1 kHz, 16-bit mono is 5,292,000 bytes, about **5.05 MiB**. Stereo doubles that to about 10.09 MiB; the app's WAV export is mono. A different decoded sample rate changes size.

At constant 192 kbps, one minute is about 1,440,000 bytes before overhead (1.37 MiB); at 128 kbps it is 960,000 bytes (0.92 MiB). These are calculations, not recorded sizes or listener-quality measurements. Actual containers and encoder behavior add variation.

Import accepts a decodable file up to ten minutes and **50 MiB**. Both limits apply. Ten minutes of 16 kHz, 16-bit mono PCM is about 18.31 MiB before the header and fits the size limit; ten minutes does not require compression. At 44.1 kHz mono it is about 50.47 MiB and exceeds it. See [import and A–D comparison](/blog/2026-09-25-takes-a-d-compare-vocal-sessions-browser/).

## Choose for the receiving workflow

Keep Original as a reference. Use WAV when an editor needs PCM; it avoids a new lossy encoding pass but can change channel layout and sample representation. Use MP3, OGG, or M4A when size and the receiving player's support suit the task. Test one exported file in the intended application before exporting a whole session.

This guide does not rank codec sound quality or establish that a particular bitrate is sufficient for every vocal assessment. Listen for the features that matter to your task, including consonants, transitions, noise, and pitch. Do not repeatedly re-encode a lossy copy when the original is available.

## Which source are you exporting?

Auto-Tune preview does not automatically replace a Controller slot. Use the processed-result download, or explicitly Save as Take, then select that slot in Controller Download. The same distinction applies to Vocal Isolator output. Keep an original slot separate if comparing your unprocessed attempt.

Local IndexedDB can restore takes subject to its approximately 24-hour expiry check and storage availability. This is a convenience cache, not an archive guarantee. Download files you need to retain. The [byte-preservation experiment](/blog/2026-10-14-original-download-byte-preservation-test/) documents the narrower Original behavior on named fixtures.

## References

- [MediaRecorder](https://developer.mozilla.org/en-US/docs/Web/API/MediaRecorder) — capture formats depend on browser support.
- [Audio file formats](https://en.wikipedia.org/wiki/Audio_file_format) — container and encoding terminology.
- Export behavior checked against the local export implementation on December 4, 2026; size figures above are arithmetic, not quality tests.
