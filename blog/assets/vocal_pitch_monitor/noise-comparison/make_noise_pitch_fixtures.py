"""A6: fixed 220 Hz target with seeded broadband, band-limited, and hum noise.

Generate PCM16 WAVs and run the current unchanged Rust import/display functions.
No singer or microphone is used. Browser observations are collected separately.
Requires NumPy, Matplotlib, rustc. Run from a checkout; --output allows an isolated rerun.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "blog/assets/vocal_pitch_monitor/noise-comparison"
RATE = 44100
SEED = 20261207
LEVELS = (20, 10, 0, -10, -20)
FRAME = 2048
HOP = 1103
EVAL_START, EVAL_END = .27, 4.23


def extract(source, marker):
    start = source.index(marker)
    opening = source.index("{", start)
    end, depth = opening + 1, 1
    while depth:
        depth += (source[end] == "{") - (source[end] == "}")
        end += 1
    return source[start:end]


def summarize(frames, gate):
    rows = [f for f in frames if EVAL_START <= f["time_s"] and f["time_s"] + FRAME / RATE <= EVAL_END]
    selected = [f["main_hz_by_gate"][str(gate)] for f in rows]
    missing = sum(f is None for f in selected)
    matched = sum(bool(f is not None and abs(1200 * np.log2(f / 220)) <= 50) for f in selected)
    values = [f for f in selected if f is not None]
    return {"gate_percent": gate, "evaluated_frames": len(rows), "within_50_cents_frames": matched,
            "missing_display_frames": missing, "wrong_display_frames": len(rows) - missing - matched,
            "no_stored_candidates_frames": sum(not f["candidates"] for f in rows),
            "agreement_percent": 100 * matched / len(rows),
            "median_selected_hz": float(np.median(values)) if values else None}


def plot_results(out, results):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    lookup = {r["case_id"]: r for r in results}
    plt.rcParams.update({"figure.facecolor": "#0f1419", "axes.facecolor": "#0f1419",
                         "text.color": "#e4e7ed", "axes.labelcolor": "#e4e7ed",
                         "xtick.color": "#b5bdcb", "ytick.color": "#b5bdcb",
                         "axes.edgecolor": "#596171", "font.size": 10})
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.5), sharey=True)
    for ax, kind, title in zip(axes, ("white", "bandlimited", "hum100"),
                               ("White noise", "Noise below 1 kHz", "100 Hz hum")):
        summaries = [lookup[f"{kind}-snr-{snr:+d}"]["summaries"][1] for snr in LEVELS]
        bottom = np.zeros(len(LEVELS))
        for key, label, color in (("within_50_cents_frames", "Within 50 cents", "#40e0d0"),
                                  ("wrong_display_frames", "Outside 50 cents", "#ba55d3"),
                                  ("missing_display_frames", "No main dot", "#596171")):
            values = np.array([s[key] / s["evaluated_frames"] * 100 for s in summaries])
            ax.bar(np.arange(len(LEVELS)), values, bottom=bottom, label=label, color=color)
            bottom += values
        ax.set_title(title)
        ax.set_xticks(np.arange(len(LEVELS)), [f"{v:+d}" for v in LEVELS])
        ax.set_xlabel("Target / noise SNR (dB)")
        ax.set_ylim(0, 100)
    axes[0].set_ylabel("Share of 157 evaluated frames (%)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, frameon=False)
    fig.suptitle("Same 220 Hz target · Pitch gate 50% · A0–C8\nNative detector counts, crosschecked against browser dots")
    fig.tight_layout(rect=(0, .10, 1, .89))
    fig.savefig(out / "noise-frame-outcomes.png", dpi=160)
    plt.close(fig)

    fig, axes = plt.subplots(3, 1, figsize=(10, 7), sharex=True, sharey=True)
    for ax, case_id, title in zip(axes, ("white-snr-+0", "bandlimited-snr-+0", "hum100-snr-+10"),
                                  ("White noise: 0 dB SNR", "Noise below 1 kHz: 0 dB SNR", "100 Hz hum: +10 dB SNR")):
        rows = [f for f in lookup[case_id]["frames"] if EVAL_START <= f["time_s"] and f["time_s"] + FRAME/RATE <= EVAL_END]
        selected = [f for f in rows if f["main_hz_by_gate"]["50"] is not None]
        ax.axhline(220, color="#40e0d0", linewidth=1, label="Known target: 220 Hz")
        ax.scatter([f["time_s"] for f in selected], [f["main_hz_by_gate"]["50"] for f in selected], s=12, color="#ba55d3", label="Selected main pitch")
        ax.set_yscale("log")
        ax.set_ylim(27.5, 4186)
        ax.set_yticks([55, 110, 220, 440, 880, 1760, 3520], ["55", "110", "220", "440", "880", "1760", "3520"])
        ax.set_title(title, loc="left")
        ax.set_ylabel("Frequency (Hz)")
        ax.grid(axis="y", alpha=.15)
    axes[0].legend(loc="upper right", frameon=False, fontsize=9)
    axes[-1].set_xlabel("Window start in WAV (s)")
    fig.suptitle("Native selected frequencies · Pitch gate 50% · A0–C8\nA missing purple dot does not mean missing audio")
    fig.tight_layout(rect=(0, 0, 1, .92))
    fig.savefig(out / "noise-selected-traces.png", dpi=160)
    plt.close(fig)


RUNNER = r'''
fn main() {
  let bytes=std::fs::read(std::env::args().nth(1).unwrap()).unwrap();
  assert_eq!(&bytes[36..40],b"data");
  let mono:Vec<f32>=bytes[44..].chunks_exact(2).map(|b|i16::from_le_bytes([b[0],b[1]]) as f32/32768.0).collect();
  println!("time_s,candidates_hz_corr,main_gate_0,main_gate_50,main_gate_100");
  for start in (0..=mono.len()-2048).step_by(1103) {
    let peaks=analyze_multiple_frequencies(&mono[start..start+2048],44100.0,rms_analysis_gate(0.1),peak_correlation_threshold(0.1));
    let mut cols=vec![format!("{:.12}",start as f64/44100.0),peaks.iter().map(|(f,a)|format!("{:.12}:{:.12}",f,a)).collect::<Vec<_>>().join(";")];
    for percent in [0.0,50.0,100.0] {
      cols.push(strongest_freq_in_midi_range_with_floor(&peaks,21,108,strongest_display_floor(sensitivity_from_percent(percent))).map(|(f,_)|format!("{:.12}",f)).unwrap_or_default());
    }
    println!("{}",cols.join(","));
  }
}
'''


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=OUT)
    args = parser.parse_args()
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    n = RATE * 4
    t = np.arange(n) / RATE
    fade = np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / (RATE * .02))
    stable = (t >= .02) & (t <= 3.98)
    target = .02 * np.sin(2 * np.pi * 220 * t)
    target_rms = float(np.sqrt(np.mean(target[stable] ** 2)))
    rng = np.random.default_rng(SEED)
    white = rng.standard_normal(n)
    spectrum = np.fft.rfft(white)
    spectrum[np.fft.rfftfreq(n, 1 / RATE) > 1000] = 0
    profiles = {"white": white, "bandlimited": np.fft.irfft(spectrum, n=n), "hum100": np.sin(2*np.pi*100*t)}
    profiles = {k: x / np.sqrt(np.mean(x[stable] ** 2)) for k, x in profiles.items()}
    cases = [("clean", None, None)] + [(f"{kind}-snr-{snr:+d}", kind, snr) for kind in profiles for snr in LEVELS]
    inputs = []
    for name, kind, snr in cases:
        noise = np.zeros(n) if kind is None else profiles[kind] * target_rms / (10 ** (snr / 20))
        mix = (target + noise) * fade
        assert np.max(np.abs(mix)) < 1, "Refuse clipping or per-case normalization"
        padded = np.concatenate([np.zeros(RATE//4), mix, np.zeros(RATE//4)])
        pcm = np.rint(padded * 32767).astype("<i2")
        path = out/(name+".wav")
        with wave.open(str(path), "wb") as wav:
            wav.setparams((1,2,RATE,len(pcm),"NONE","not compressed"))
            wav.writeframes(pcm.tobytes())
        readback = pcm.astype(float)/32768
        stable_readback = readback[int(EVAL_START*RATE):int(EVAL_END*RATE)]
        inputs.append({"case_id":name,"file":path.name,"noise_kind":kind or "none","snr_db":snr,
                       "wav_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
                       "target_rms_before_quantization":target_rms,
                       "noise_rms_before_quantization":float(np.sqrt(np.mean(noise[stable]**2))),
                       "mixture_rms_dbfs_readback":float(20*np.log10(np.sqrt(np.mean(stable_readback**2)))),
                       "mixture_peak_dbfs_readback":float(20*np.log10(np.max(np.abs(readback))))})
    main_source=(ROOT/"src/main.rs").read_text()
    detector=main_source[main_source.index("const MAX_PITCH_PEAKS_PER_SLICE:"):main_source.index("const MAX_UPLOAD_SECONDS:")]
    plot=(ROOT/"src/tools/pitch_plot.rs").read_text()
    display="\n".join(extract(plot,marker) for marker in ["fn midi_from_freq(","pub fn strongest_freq_in_midi_range_with_floor(","pub fn sensitivity_slider_unit(","pub fn sensitivity_from_percent(","fn sensitivity_lerp(","pub fn strongest_display_floor(","pub fn rms_analysis_gate(","pub fn peak_correlation_threshold("])
    source=detector+"\n"+display+RUNNER
    (out/"detector-reproduction.rs").write_text(source)
    results=[]
    with tempfile.TemporaryDirectory() as directory:
        binary=Path(directory)/"noise-pitch"
        subprocess.run(["rustc","--edition=2021","-O","-A","warnings",str(out/"detector-reproduction.rs"),"-o",str(binary)],check=True)
        for row in inputs:
            output=subprocess.check_output([str(binary),str(out/row["file"])],text=True)
            (out/(row["case_id"]+"-native.csv")).write_text(output)
            frames=[]
            for f in csv.DictReader(io.StringIO(output)):
                frames.append({"time_s":float(f["time_s"]),"candidates":[list(map(float,p.split(":"))) for p in f["candidates_hz_corr"].split(";") if p],
                               "main_hz_by_gate":{str(g):float(f[f"main_gate_{g}"]) if f[f"main_gate_{g}"] else None for g in (0,50,100)}})
            summaries=[summarize(frames,g) for g in (0,50,100)]
            results.append({"case_id":row["case_id"],"summaries":summaries,"frames":frames})
            print(row["case_id"],summaries[1],flush=True)
    (out/"inputs.json").write_text(json.dumps({"role":"Deterministic synthetic signal/noise experiment; no human or microphone", "generated_on":"2026-12-07","sample_rate":RATE,"duration_s":4.5,"tone_hz":220,"tone_peak":.02,"seed":SEED,"fade_s":.02,"padding_each_end_s":.25,"evaluation_interval_s":[EVAL_START,EVAL_END],"evaluation_rule":"Count only frames fully inside the non-faded tone interval", "noise_profiles":"Seeded Gaussian white; same white realization Fourier-limited to <=1000 Hz; pure 100 Hz hum. Same realization within each profile across SNRs.","target_component_sha256":hashlib.sha256((target*fade).astype('<f8').tobytes()).hexdigest(),"snr_definition":"20 log10(target component RMS / noise component RMS) on the unfaded interval, before final PCM16 rounding; no mixture normalization","files":inputs},indent=2)+"\n")
    (out/"native-results.json").write_text(json.dumps({"method":"Current Rust detector and display-selection functions, copied unchanged and compiled natively. This file is not browser evidence.","source_sha256":hashlib.sha256(source.encode()).hexdigest(),"rustc":subprocess.check_output(["rustc","--version"],text=True).strip(),"sample_rate":RATE,"frame_samples":FRAME,"hop_samples":HOP,"rms_gate":.00008,"peak_threshold":.12,"midi_window":[21,108],"results":results},indent=2)+"\n")
    with (out/"native-summary.csv").open("w",newline="") as file:
        fields=["case_id","gate_percent","evaluated_frames","within_50_cents_frames","missing_display_frames","wrong_display_frames","no_stored_candidates_frames","agreement_percent","median_selected_hz"]
        writer=csv.DictWriter(file,fieldnames=fields,lineterminator="\n");writer.writeheader()
        for r in results:
            writer.writerows({"case_id":r["case_id"],**s} for s in r["summaries"])
    plot_results(out, results)
    (out / "make_noise_pitch_fixtures.py").write_bytes(Path(__file__).read_bytes())


if __name__ == "__main__":
    main()
