"""A7: generate known pitch timelines and run the current Rust pitch detector.

Run from the repository's scripts/ with NumPy, Matplotlib, and rustc installed.
Browser measurements are collected separately by verify_pitch_timing.py.
"""

import argparse
import csv
import hashlib
import io
import json
import math
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

from make_noise_pitch_fixtures import FRAME, HOP, RATE, ROOT, RUNNER, extract


OUT = ROOT / "blog/assets/vocal_pitch_monitor/pitch-timing"
A3 = 220.0
E4 = A3 * 2 ** (7 / 12)
PEAK = 0.08
GATES = (50, 100)
TOLERANCE_CENTS = 50
DURATIONS_MS = (10, 20, 30, 45, 60, 90, 160)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n")


def segment(label, start, end, start_hz, end_hz=None):
    return {
        "segment": label,
        "start_sample": start,
        "end_sample_exclusive": end,
        "start_hz": start_hz,
        "end_hz": start_hz if end_hz is None else end_hz,
    }


def with_fades(signal, samples):
    fade = np.linspace(0, 1, samples)
    signal[:samples] *= fade
    signal[-samples:] *= fade[::-1]
    return signal


def fixtures():
    for name, offset in (("short-notes-aligned", 0), ("short-notes-offset", HOP // 2)):
        audio = np.zeros(HOP * 190)
        segments = []
        for index, ms in enumerate(DURATIONS_MS):
            start = (20 + 25 * index) * HOP + offset
            length = round(ms * RATE / 1000)
            samples = np.arange(length)
            audio[start : start + length] = with_fades(
                PEAK * np.sin(2 * np.pi * A3 * samples / RATE), round(.003 * RATE)
            )
            segments.append(segment(f"{ms} ms", start, start + length, A3))
        yield name, audio, segments

    start, change, end = (round(t * RATE) for t in (.25, 1.25, 2.65))
    for name, slide_ms in (("pitch-step", 0), ("slide-100ms", 100), ("slide-500ms", 500)):
        slide_end = change + round(slide_ms * RATE / 1000)
        segments = [segment("A3 hold", start, change, A3)]
        frequencies = [np.full(change - start, A3)]
        if slide_ms:
            segments.append(segment("A3 to E4 slide", change, slide_end, A3, E4))
            progress = np.arange(slide_end - change) / (slide_end - change)
            frequencies.append(A3 * (E4 / A3) ** progress)
        segments.append(segment("E4 hold", slide_end, end, E4))
        frequencies.append(np.full(end - slide_end, E4))
        # The frequency controls the phase increment; phase carries through the changes.
        phase_cycles = np.r_[0, np.cumsum(np.concatenate(frequencies)[:-1])] / RATE
        audio = np.zeros(3 * RATE)
        audio[start:end] = with_fades(PEAK * np.sin(2 * np.pi * phase_cycles), round(.01 * RATE))
        yield name, audio, segments


def detector_source():
    main = (ROOT / "src/main.rs").read_text()
    detector = main[main.index("const MAX_PITCH_PEAKS_PER_SLICE:") : main.index("const MAX_UPLOAD_SECONDS:")]
    plot = (ROOT / "src/tools/pitch_plot.rs").read_text()
    functions = (
        "fn midi_from_freq(", "pub fn strongest_freq_in_midi_range_with_floor(",
        "pub fn sensitivity_slider_unit(", "pub fn sensitivity_from_percent(",
        "fn sensitivity_lerp(", "pub fn strongest_display_floor(",
        "pub fn rms_analysis_gate(", "pub fn peak_correlation_threshold(",
    )
    return detector + "\n" + "\n".join(extract(plot, marker) for marker in functions) + RUNNER


def pitch_at(segments, sample):
    for part in segments:
        start, end = part["start_sample"], part["end_sample_exclusive"]
        if start <= sample < end:
            return part["start_hz"] * (part["end_hz"] / part["start_hz"]) ** ((sample - start) / (end - start))
    return None


def error_cents(hz, target):
    return 1200 * math.log2(hz / target)


def read_frames(binary, path, segments):
    output = subprocess.check_output([str(binary), str(path)], text=True)
    for index, row in enumerate(csv.DictReader(io.StringIO(output))):
        start = index * HOP
        yield {
            "start_sample": start,
            "time_s": float(row["time_s"]),
            "target_at_window_start_hz": pitch_at(segments, start),
            "target_at_window_midpoint_hz": pitch_at(segments, start + FRAME / 2),
            "candidates_hz_corr": row["candidates_hz_corr"],
            **{f"main_gate_{g}": float(row[f"main_gate_{g}"]) if row[f"main_gate_{g}"] else None for g in GATES},
        }


def summarize(name, segments, frames, gate):
    starts = [row["start_sample"] for row in frames]
    main = [row[f"main_gate_{gate}"] for row in frames]
    summary = {"gate_percent": gate}
    if name.startswith("short-notes"):
        summary["notes"] = []
        for note in segments:
            onset, end = note["start_sample"], note["end_sample_exclusive"]
            overlap = [i for i, start in enumerate(starts) if start < end and start + FRAME > onset]
            selected = [i for i in overlap if main[i] is not None]
            near = [i for i in selected if abs(error_cents(main[i], A3)) <= TOLERANCE_CENTS]
            summary["notes"].append({
                "segment": note["segment"],
                "overlapping_windows": len(overlap),
                "within_50_cents": len(near),
                "outside_50_cents": len(selected) - len(near),
                "no_main_dot": len(overlap) - len(selected),
                "within_50_cents_ms_from_onset": [(starts[i] - onset) * 1000 / RATE for i in near],
            })
    elif name == "pitch-step":
        boundary = segments[1]["start_sample"]
        # Include the windows touching both notes, and one hop either side for context.
        nearby = [i for i, start in enumerate(starts) if boundary - FRAME - HOP <= start < boundary + 2 * HOP]
        summary["step_windows"] = [{
            "ms_from_step": (starts[i] - boundary) * 1000 / RATE,
            "straddles_step": starts[i] < boundary < starts[i] + FRAME,
            "main_hz": main[i],
        } for i in nearby]
    else:
        slide = segments[1]
        inside = [i for i, start in enumerate(starts)
                  if slide["start_sample"] <= start and start + FRAME <= slide["end_sample_exclusive"]]
        selected = [i for i in inside if main[i] is not None]
        summary["slide_windows"] = len(inside)
        summary["no_main_dot"] = len(inside) - len(selected)
        for position in ("start", "midpoint"):
            errors = [abs(error_cents(main[i], frames[i][f"target_at_window_{position}_hz"])) for i in selected]
            summary[f"median_absolute_cents_at_{position}"] = float(np.median(errors)) if errors else None
            summary[f"within_50_cents_at_{position}"] = sum(value <= TOLERANCE_CENTS for value in errors)
    return summary


def plot_results(out, files, results, summaries):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    truth, detected = "#16796f", "#663bbb"
    plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})
    fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharex=True, sharey=True)
    for ax, title, name in zip(axes, ("On the frame grid", "12.5 ms later"),
                               ("short-notes-aligned", "short-notes-offset")):
        notes = summaries[name][0]["notes"]
        for y, (duration, note) in enumerate(zip(DURATIONS_MS, notes)):
            ax.hlines(y, 0, duration, color=truth, linewidth=6, alpha=.32)
            dots = note["within_50_cents_ms_from_onset"]
            ax.scatter(dots, [y] * len(dots), color=detected, s=24, zorder=3)
        ax.axvline(0, color=truth, linewidth=1, alpha=.6)
        ax.set(title=title, xlabel="Time from tone onset (ms)", xlim=(-52, 167))
        ax.grid(axis="x", alpha=.2)
    axes[0].set(yticks=list(range(len(DURATIONS_MS))), yticklabels=DURATIONS_MS, ylabel="Tone duration (ms)")
    fig.legend(handles=[Line2D([], [], color=truth, alpha=.32, lw=6, label="Tone in the WAV"),
                        Line2D([], [], color=detected, marker="o", ls="", label="Main dot within 50 cents of A3")],
               loc="lower center", ncol=2, frameon=False)
    fig.tight_layout(rect=(0, .12, 1, 1))
    fig.savefig(out / "short-note-timing.png", dpi=150)
    plt.close(fig)

    fig, axes = plt.subplots(3, 1, figsize=(8.5, 7), sharex=True)
    for ax, title, file in zip(axes, ("Instant step", "100 ms slide", "500 ms slide"), files[2:]):
        parts = file["segments"]
        change = parts[1]["start_sample"]
        scale = 1000 / RATE
        for part in parts:
            samples = np.linspace(part["start_sample"], part["end_sample_exclusive"], 51)
            cents = np.linspace(error_cents(part["start_hz"], A3), error_cents(part["end_hz"], A3), len(samples))
            ax.plot((samples - change) * scale, cents, color=truth, linewidth=2)
        is_step = file["case_id"] == "pitch-step"
        if is_step:
            ax.vlines(0, 0, 700, color=truth, linewidth=2)
        rows = [row for row in results[file["case_id"]] if row["main_gate_50"] is not None]
        ax.scatter([(row["start_sample"] - change) * scale for row in rows],
                   [error_cents(row["main_gate_50"], A3) for row in rows], color=detected, s=24, zorder=3)
        ax.axvline(0, color=truth, alpha=.25)
        ax.set(title=title, xlim=(-125, 625), ylim=(-1350 if is_step else -90, 820),
               yticks=[-1200, 0, 700] if is_step else [0, 350, 700])
        ax.grid(axis="y", alpha=.18)
    axes[1].set_ylabel("Pitch (cents above A3)")
    axes[-1].set_xlabel("Time from start of pitch change (ms)")
    fig.legend(handles=[Line2D([], [], color=truth, lw=2, label="Reference pitch"),
                        Line2D([], [], color=detected, marker="o", ls="", label="Main dot at window start")],
               loc="lower center", ncol=2, frameon=False)
    fig.tight_layout(rect=(0, .065, 1, 1))
    fig.savefig(out / "transition-timing.png", dpi=150)
    plt.close(fig)


def write_csv(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUT)
    out = parser.parse_args().output
    out.mkdir(parents=True, exist_ok=True)
    runner = out / "detector-reproduction.rs"
    runner.write_text(detector_source())

    files = []
    results, summaries = {}, {}
    with tempfile.TemporaryDirectory() as directory:
        binary = Path(directory) / "pitch-timing"
        subprocess.run(["rustc", "--edition=2021", "-O", "-A", "warnings", str(runner), "-o", str(binary)], check=True)
        for name, audio, segments in fixtures():
            path = out / f"{name}.wav"
            pcm = np.rint(audio * 32767).astype("<i2")
            with wave.open(str(path), "wb") as wav:
                wav.setparams((1, 2, RATE, len(pcm), "NONE", "not compressed"))
                wav.writeframes(pcm.tobytes())
            files.append({"case_id": name, "file": path.name, "wav_sha256": sha256(path),
                          "samples": len(pcm), "segments": segments})
            frames = list(read_frames(binary, path, segments))
            results[name] = frames
            summaries[name] = [summarize(name, segments, frames, gate) for gate in GATES]
    write_json(out / "inputs.json", {"sample_rate": RATE, "frame_samples": FRAME, "hop_samples": HOP,
              "format": "mono PCM16 WAV", "nominal_peak": PEAK, "files": files})
    write_json(out / "native-summary.json", {
        "rustc": subprocess.check_output(["rustc", "--version"], text=True).strip(),
        "runner_sha256": sha256(runner), "tolerance_cents": TOLERANCE_CENTS,
        "midi_range": [21, 108], "results": summaries,
    })
    write_csv(out / "truth-timeline.csv", [
        {"case_id": part["case_id"], "start_ms": section["start_sample"] * 1000 / RATE,
         "end_ms_exclusive": section["end_sample_exclusive"] * 1000 / RATE, **section}
        for part in files for section in part["segments"]
    ])
    write_csv(out / "native-frames.csv", [{"case_id": name, **row} for name, frames in results.items() for row in frames])
    plot_results(out, files, results, summaries)
    (out / Path(__file__).name).write_bytes(Path(__file__).read_bytes())


if __name__ == "__main__":
    main()
