"""Generate a clean/noisy VocalSet comparison and run the unchanged import detector.

Run from the repository with Python, NumPy, Matplotlib, and rustc.
The reference clip and its attribution are already in the repository.
"""

import argparse
import csv
import json
import math
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

from make_pitch_timing_fixtures import (
    FRAME, GATES, HOP, RATE, ROOT, detector_source, sha256, write_json,
)


SOURCE = ROOT / "blog/assets/vocal_isolator/reference-mixture"
OUT = ROOT / "blog/assets/vocal_pitch_monitor/vocal-noise"
START, END = RATE // 2, 13 * RATE // 2
SEED = 20261214
CUTOFF_HZ = 1000
SNR_LEVELS = (10, 0)
TOLERANCE_CENTS = 50
BASELINE_GATE = 50


def rms(samples):
    return float(np.sqrt(np.mean(samples ** 2)))


def reference_samples(path):
    with wave.open(str(path)) as wav:
        assert (wav.getframerate(), wav.getsampwidth(), wav.getnchannels(), wav.getnframes()) == (
            RATE, 2, 2, 7 * RATE,
        )
        pcm = np.frombuffer(wav.readframes(wav.getnframes()), dtype="<i2").reshape(-1, 2)
    assert np.array_equal(pcm[:, 0], pcm[:, 1]), "Reference channels must be identical"
    vocal = pcm[:, 0].astype(np.float64) / 32768
    assert not np.any(vocal[:START]) and not np.any(vocal[END:])
    return vocal


def make_noise():
    length = END - START
    white = np.random.default_rng(SEED).standard_normal(length)
    spectrum = np.fft.rfft(white)
    frequencies = np.fft.rfftfreq(length, 1 / RATE)
    spectrum[(frequencies == 0) | (frequencies > CUTOFF_HZ)] = 0
    noise = np.fft.irfft(spectrum, n=length)
    edge = round(.02 * RATE)
    fade = np.linspace(0, 1, edge)
    noise[:edge] *= fade
    noise[-edge:] *= fade[::-1]
    return noise / rms(noise)


def write_wav(path, mixture):
    pcm = np.rint(mixture * 32768)
    assert np.min(pcm) >= -32768 and np.max(pcm) <= 32767, "Mixture would clip"
    with wave.open(str(path), "wb") as wav:
        wav.setparams((1, 2, RATE, len(pcm), "NONE", "not compressed"))
        wav.writeframes(pcm.astype("<i2").tobytes())


def generate_wavs(out):
    manifest = json.loads((SOURCE / "source.json").read_text())
    path = SOURCE / "vocal-reference.wav"
    reference = next(f for f in manifest["files"] if f["file"] == path.name)
    assert sha256(path) == reference["sha256"], "Reference WAV differs from the source manifest"
    vocal = reference_samples(path)
    vocal_rms = rms(vocal[START:END])
    noise = make_noise()
    files = []
    for name, snr in [("vocal-clean", None), *((f"vocal-noise-{db}db-snr", db) for db in SNR_LEVELS)]:
        mixture = vocal.copy()
        noise_rms = 0.0 if snr is None else vocal_rms / 10 ** (snr / 20)
        mixture[START:END] += noise * noise_rms
        output = out / (name + ".wav")
        write_wav(output, mixture)
        files.append({
            "case_id": name,
            "file": output.name,
            "wav_sha256": sha256(output),
            "samples": len(mixture),
            "snr_db": snr,
            "noise_rms": noise_rms,
            "peak_dbfs_before_rounding": 20 * math.log10(float(np.max(np.abs(mixture)))),
        })
    write_json(out / "inputs.json", {
        "source_doi": manifest["source_doi"],
        "source_member": manifest["source_member"],
        "source_license": manifest["license"],
        "reference_wav_sha256": reference["sha256"],
        "reference_edits": "Use one channel of the identical stereo pair in the saved 7-second reference. Preserve all vocal samples across comparisons before PCM rounding.",
        "wav_format": "44.1 kHz mono PCM16",
        "active_samples": [START, END],
        "sample_rate": RATE,
        "vocal_rms": vocal_rms,
        "noise": {"seed": SEED, "fft_upper_hz_before_fade": CUTOFF_HZ, "edge_fade_seconds": .02},
        "snr_definition": "20 log10(vocal RMS / added-noise RMS) over the six-second excerpt before rounding. No per-file normalization.",
        "files": files,
    })
    return files


def measure(out, files):
    runner = out / "detector-reproduction.rs"
    runner.write_text(detector_source(), encoding="utf-8")
    with tempfile.TemporaryDirectory() as work:
        binary = Path(work) / "detector"
        subprocess.run(
            ["rustc", "--edition=2021", "-O", "-A", "warnings", str(runner), "-o", str(binary)],
            check=True,
        )
        all_frames = {}
        for file in files:
            output = subprocess.check_output([str(binary), str(out / file["file"])], text=True)
            all_frames[file["case_id"]] = list(csv.DictReader(output.splitlines()))
    fields = ["case_id", "start_sample", "time_s", "candidates_hz_corr"] + [f"main_gate_{g}" for g in GATES]
    with (out / "native-frames.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fields, lineterminator="\n")
        writer.writeheader()
        for case, frames in all_frames.items():
            for i, frame in enumerate(frames):
                writer.writerow({
                    "case_id": case, "start_sample": i * HOP,
                    **{key: frame[key] for key in fields[2:]},
                })
    return all_frames


def main_hz(frame, gate):
    value = frame[f"main_gate_{gate}"]
    return float(value) if value else None


def summarize(out, all_frames):
    clean = all_frames["vocal-clean"]
    active = [i for i in range(len(clean)) if START <= i * HOP and i * HOP + FRAME <= END]
    reference = {i: main_hz(clean[i], BASELINE_GATE) for i in active if main_hz(clean[i], BASELINE_GATE)}
    results = []
    for case, frames in all_frames.items():
        assert len(frames) == len(clean)
        for gate in GATES:
            match = shifted = missing = 0
            for index, hz in reference.items():
                selected = main_hz(frames[index], gate)
                if selected is None:
                    missing += 1
                elif abs(1200 * math.log2(selected / hz)) <= TOLERANCE_CENTS:
                    match += 1
                else:
                    shifted += 1
            results.append({
                "case_id": case, "gate_percent": gate,
                "within_50_cents": match, "outside_50_cents": shifted, "no_main_dot": missing,
                "main_dots_outside_reference_in_excerpt": sum(
                    main_hz(frames[i], gate) is not None for i in active if i not in reference
                ),
            })
    write_json(out / "native-summary.json", {
        "metric": "Detector agreement against the clean file at Pitch gate 50%. No manually annotated fundamental frequency.",
        "tolerance_cents": TOLERANCE_CENTS,
        "frame_samples": FRAME, "hop_samples": HOP, "sample_rate": RATE,
        "display_midi_range": [21, 108],
        "baseline_gate_percent": BASELINE_GATE,
        "active_frames": len(active), "reference_frames": len(reference),
        "native_frames_sha256": sha256(out / "native-frames.csv"),
        "runner_sha256": sha256(out / "detector-reproduction.rs"),
        "results": results,
    })
    print(f"{len(reference)} reference frames out of {len(active)} inside the excerpt")
    for row in results:
        print(row)


def plot(out, all_frames):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    def series(frames):
        t = np.array([float(frame["time_s"]) for frame in frames])
        hz = np.array([main_hz(frame, BASELINE_GATE) or np.nan for frame in frames])
        return t, 69 + 12 * np.log2(hz / 440)

    colors = {"background": "#0f1419", "text": "#e4e7ed", "clean": "#40e0d0", "mix": "#cf79e6"}
    plt.rcParams.update({
        "figure.facecolor": colors["background"], "axes.facecolor": colors["background"],
        "text.color": colors["text"], "axes.labelcolor": colors["text"],
        "xtick.color": colors["text"], "ytick.color": colors["text"], "axes.edgecolor": "#596171",
    })
    clean_x, clean_y = series(all_frames["vocal-clean"])
    fig, axes = plt.subplots(3, 1, figsize=(9, 6), sharex=True, sharey=True, constrained_layout=True)
    labels = ("Clean vocal", "Same vocal + noise at +10 dB SNR", "Same vocal + noise at 0 dB SNR")
    for ax, (case, frames), label in zip(axes, all_frames.items(), labels):
        x, y = series(frames)
        ax.axvspan(START / RATE, END / RATE, alpha=.16, color="#596171")
        if case == "vocal-clean":
            ax.scatter(x, y, s=8, color=colors["clean"], label="Clean vocal's main dots")
        else:
            ax.scatter(clean_x, clean_y, s=8, color=colors["clean"], alpha=.35, label="Clean vocal's main dots")
            ax.scatter(x, y, s=11, color=colors["mix"], label="Noisy file's main dots")
            ax.legend(loc="upper right", fontsize=8, frameon=False)
        ax.set_title(label, loc="left", fontsize=11)
        ax.set_ylabel("Pitch")
        ax.set_yticks([24, 36, 48, 60, 72, 84, 96, 108], [f"C{o}" for o in range(1, 9)])
        ax.set_ylim(21, 108)
        ax.grid(axis="y", alpha=.15)
    axes[-1].set(xlim=(0, 7), xlabel="Window start in WAV (s)")
    fig.suptitle("One vocal recording with added noise · Pitch gate 50% · A0–C8")
    fig.savefig(out / "vocal-noise-traces.png", dpi=160)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT)
    out = parser.parse_args().output
    out.mkdir(parents=True, exist_ok=True)
    files = generate_wavs(out)
    frames = measure(out, files)
    summarize(out, frames)
    plot(out, frames)
    (out / Path(__file__).name).write_bytes(Path(__file__).read_bytes())


if __name__ == "__main__":
    main()
