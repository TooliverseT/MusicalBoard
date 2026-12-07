use std::collections::{HashMap, VecDeque};
const MAX_PITCH_PEAKS_PER_SLICE: usize = 3;

// multi-frequency 분석 함수 추가
fn analyze_multiple_frequencies(
    buffer: &[f32],
    sample_rate: f64,
    sensitivity: f32,
    peak_threshold: f32,
) -> Vec<(f64, f32)> {
    // A0~C8 범위로 확장 (A0: 27.5Hz, C8: 4186Hz)
    const MIN_FREQ: f64 = 27.5; // A0 주파수
    const MAX_FREQ: f64 = 4186.0; // C8 주파수
    let peak_threshold = peak_threshold.clamp(0.12, 0.98);
    const ABSOLUTE_MIN_FREQ: f64 = 20.0; // 검출 가능한 절대 최소 주파수 (A0보다 약간 낮게)
    const ABSOLUTE_MAX_FREQ: f64 = 5000.0; // 검출 가능한 절대 최대 주파수 (C8보다 약간 높게)

    let rms = (buffer.iter().map(|&x| x * x).sum::<f32>() / buffer.len() as f32).sqrt();
    if rms < sensitivity {
        return Vec::new();
    }

    // 검출 가능한 절대 범위로 lag 범위 계산
    let absolute_min_lag = (sample_rate / ABSOLUTE_MAX_FREQ).max(1.0) as usize;
    let absolute_max_lag = (sample_rate / ABSOLUTE_MIN_FREQ) as usize;

    // 버퍼 길이보다 큰 lag는 계산할 수 없으므로 제한
    let absolute_max_lag = absolute_max_lag.min(buffer.len() - 1);

    // min_lag가 max_lag보다 크면 값을 교체하여 오류 방지
    let (absolute_min_lag, absolute_max_lag) = if absolute_min_lag > absolute_max_lag {
        (1, absolute_min_lag.min(buffer.len() - 1))
    } else {
        (absolute_min_lag, absolute_max_lag)
    };

    // 상관관계 계산 범위는 넓게 잡되, 유효 주파수 판정은 MIN_FREQ~MAX_FREQ로 제한
    let target_min_lag = (sample_rate / MAX_FREQ) as usize;
    let target_max_lag = (sample_rate / MIN_FREQ) as usize;

    // 모든 lag에 대한 상관관계 계산 (넓은 범위)
    let mut correlations = Vec::with_capacity(absolute_max_lag + 1);
    correlations.push(0.0); // 0 lag 값

    for lag in 1..=absolute_max_lag {
        let mut sum = 0.0;
        for i in 0..(buffer.len() - lag) {
            sum += buffer[i] * buffer[i + lag];
        }
        correlations.push(sum);
    }

    // 모든 lag에 대한 상관관계 값 중 최댓값 찾기
    let max_corr = if absolute_min_lag < absolute_max_lag {
        *correlations
            .iter()
            .skip(absolute_min_lag)
            .take(absolute_max_lag - absolute_min_lag)
            .max_by(|a, b| a.partial_cmp(b).unwrap())
            .unwrap_or(&0.0)
    } else {
        // min_lag가 max_lag보다 크거나 같은 경우
        0.0
    };

    // 임계값 설정 (모바일 등 저신호에서는 peak_threshold를 낮춰 피크 검출 완화)
    let threshold = max_corr * peak_threshold;

    // 피크 찾기 (전체 범위에서)
    let mut peaks = Vec::new();
    for lag in absolute_min_lag..=absolute_max_lag {
        let corr = correlations[lag];

        // 주변 값보다 큰지 확인 (피크 찾기)
        if corr > threshold
            && (lag <= absolute_min_lag + 1 || corr > correlations[lag - 1])
            && (lag >= absolute_max_lag - 1 || corr > correlations[lag + 1])
        {
            let frequency = sample_rate / lag as f64;

            // 주파수가 범위를 벗어나면 명확히 표시
            let amplitude = (corr / max_corr) as f32;

            if frequency >= MIN_FREQ && frequency <= MAX_FREQ {
                // 정상 범위 주파수는 그대로 추가
                peaks.push((frequency, amplitude));
            } else {
                // 범위 밖 주파수는 특별히 표시 (진폭에 0.5 곱하기)
                // 이는 UI에서 범위 밖 주파수를 표시하되 약하게 표시하는데 사용할 수 있음
                peaks.push((frequency, amplitude * 0.5));
            }
        }
    }

    // 진폭 기준 내림차순 정렬 후 상위 N개만 history에 보관
    peaks.sort_by(|a, b| b.1.partial_cmp(&a.1).unwrap());
    peaks.truncate(MAX_PITCH_PEAKS_PER_SLICE);

    peaks
}


pub fn sensitivity_slider_unit(sensitivity: f32) -> f32 {
    let s = sensitivity.clamp(0.001, 0.1);
    (s - 0.001) / (0.1 - 0.001)
}
pub fn sensitivity_from_percent(percent: f32) -> f32 {
    let p = percent.clamp(0.0, 100.0) / 100.0;
    (0.001 + p * 0.099).clamp(0.001, 0.1)
}
pub fn sensitivity_percent(sensitivity: f32) -> f32 {
    sensitivity_slider_unit(sensitivity) * 100.0
}
fn sensitivity_lerp(at_lo: f32, at_hi: f32, sensitivity: f32) -> f32 {
    let t = sensitivity_slider_unit(sensitivity);
    at_lo + t * (at_hi - at_lo)
}
pub fn strongest_display_floor(sensitivity: f32) -> f32 {
    sensitivity_lerp(0.98, 0.10, sensitivity)
}
pub fn heatmap_measurement_floor(sensitivity: f32) -> f32 {
    sensitivity_lerp(0.96, 0.06, sensitivity)
}
pub fn range_measurement_floor(sensitivity: f32) -> f32 {
    sensitivity_lerp(0.99, 0.16, sensitivity)
}
#[derive(Default)]
struct NoteHeatmapAgg {
    sum: u64,
    count: u32,
    samples: Vec<u8>,
}

impl NoteHeatmapAgg {
    fn push(&mut self, score: u8) {
        self.sum += score as u64;
        self.count += 1;
        self.samples.push(score);
    }

    fn mean(&self) -> f64 {
        if self.count == 0 {
            0.0
        } else {
            self.sum as f64 / f64::from(self.count)
        }
    }

    /// Accuracy 색상: 평균만 쓰면 나쁜 순간이 묻혀 빨강이 안 보임 → p25(짧은 샘플은 최솟값).
    fn accuracy_color_score(&self) -> f64 {
        if self.samples.is_empty() {
            return 0.0;
        }
        if self.samples.len() < 4 {
            return self
                .samples
                .iter()
                .map(|&s| f64::from(s))
                .fold(f64::INFINITY, f64::min);
        }
        let mut sorted = self.samples.clone();
        sorted.sort_unstable();
        let n = sorted.len();
        let idx = (((n - 1) as f64) * 0.25).floor() as usize;
        f64::from(sorted[idx])
    }
}

struct Aggregates {
    session_mean: Option<f64>,
    note_scores: HashMap<i32, NoteHeatmapAgg>,
    /// 원시: 한 번이라도 잡힌 최저·최고 MIDI (히트맵 등)
    min_midi: Option<i32>,
    max_midi: Option<i32>,
    /// 노이즈 완화: 충분한 표본이 쌓인 음만 반영한 관측 음역 (패널·추정·세로선)
    obs_lo: Option<i32>,
    obs_hi: Option<i32>,
}

fn nearest_midi_and_f_ref(f: f64) -> Option<(i32, f64)> {
    if f <= 0.0 || !f.is_finite() {
        return None;
    }
    let m = (12.0 * (f / 440.0).log2() + 69.0).round() as i32;
    let m = m.clamp(1, 127);
    let f_ref = 440.0 * 2f64.powf((m as f64 - 69.0) / 12.0);
    Some((m, f_ref))
}

fn cents_abs(f: f64, f_ref: f64) -> f64 {
    (1200.0 * (f / f_ref).log2()).abs()
}

/// LIVE·재생 읽기용: 약간 완화된 곡선.
fn instant_score_from_cents(c: f64) -> u8 {
    score_from_cents_curve(c, 14.0, 40.0, 72.0, 88.0)
}

/// 히트맵 Accuracy·세션 SCORE: ±12¢ 만점, 25¢·44¢·68¢ 구간에서 단계적으로 하락 (LIVE보다 엄격).
fn heatmap_accuracy_score_from_cents(c: f64) -> u8 {
    score_from_cents_curve(c, 12.0, 25.0, 44.0, 68.0)
}

fn score_from_cents_curve(c: f64, a: f64, b: f64, c_hi: f64, d: f64) -> u8 {
    const SLOPE_AB: f64 = 1.65;
    const SLOPE_BC: f64 = 1.28;
    let v_b = 100.0 - SLOPE_AB * (b - a);
    let v_c = v_b - SLOPE_BC * (c_hi - b);
    let s = if c <= a {
        100.0
    } else if c <= b {
        100.0 - SLOPE_AB * (c - a)
    } else if c <= c_hi {
        v_b - SLOPE_BC * (c - b)
    } else if c <= d {
        v_c * (1.0 - (c - c_hi) / (d - c_hi)).max(0.0)
    } else {
        0.0
    };
    s.clamp(0.0, 100.0).round() as u8
}

fn instant_score_for_freq(f: f64) -> Option<(i32, u8)> {
    let (m, f_ref) = nearest_midi_and_f_ref(f)?;
    Some((m, instant_score_from_cents(cents_abs(f, f_ref))))
}

fn heatmap_accuracy_score_for_freq(f: f64) -> Option<(i32, u8)> {
    let (m, f_ref) = nearest_midi_and_f_ref(f)?;
    Some((m, heatmap_accuracy_score_from_cents(cents_abs(f, f_ref))))
}

/// 재생 중이면 `playback_time`에 가장 가까운 프레임의 피크 목록, 아니면 마지막 녹음 프레임.
fn freqs_for_amplitude_gate(
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    is_playing: bool,
    playback_time: Option<f64>,
) -> Option<&[(f64, f32)]> {
    if is_playing {
        let pt = playback_time?;
        let (_, freqs) = history.iter().min_by(|(t1, _), (t2, _)| {
            let d1 = (t1 - pt).abs();
            let d2 = (t2 - pt).abs();
            d1.partial_cmp(&d2).unwrap_or(std::cmp::Ordering::Equal)
        })?;
        Some(freqs.as_slice())
    } else {
        history.back().map(|(_, fr)| fr.as_slice())
    }
}

fn passes_amplitude_gate(
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    is_playing: bool,
    playback_time: Option<f64>,
    floor: f32,
) -> bool {
    if is_playing {
        return match freqs_for_amplitude_gate(history, true, playback_time) {
            Some(fr) => strongest_freq_meeting_floor(fr, floor).is_some(),
            None => false,
        };
    }
    match history.back() {
        Some((_, fr)) => {
            if fr.is_empty() {
                true
            } else {
                strongest_freq_meeting_floor(fr.as_slice(), floor).is_some()
            }
        }
        None => true,
    }
}

/// 캔버스 "Now" 배지: ♪ + 음 이름, **원시** 0–100 점수(표시는 EMA로 완화).
fn now_readout_for_canvas(
    current_freq: f64,
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    is_playing: bool,
    playback_time: Option<f64>,
    sensitivity: f32,
    midi_lo: i32,
    midi_hi: i32,
) -> Option<(i32, String, u8)> {
    if current_freq <= 0.0 || !current_freq.is_finite() {
        return None;
    }
    let floor = strongest_display_floor(sensitivity);
    if !passes_amplitude_gate(history, is_playing, playback_time, floor) {
        return None;
    }
    let (m, s) = instant_score_for_freq(current_freq)?;
    let lo = midi_lo.min(midi_hi);
    let hi = midi_lo.max(midi_hi);
    if m < lo || m > hi {
        return None;
    }
    let note = format!("\u{266a} {}", note_name_from_midi(m));
    Some((m, note, s))
}

/// 히스토리 타임스탬프가 없거나 짧을 때 쓰는 프레임 간격(초) 추정.
const RANGE_HIST_FRAME_DT_FALLBACK: f64 = 0.1;

/// 연속 가창·누적 시간 게이트 (히트맵 / RANGE 각각 적응).
struct VocalGatePolicy {
    frame_dt: f64,
    amp_floor: f32,
    min_score: u8,
    min_run_frames: u32,
    min_run_secs: f64,
    min_note_total_secs: f64,
}

fn adaptive_vocal_policy(
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    sensitivity: f32,
    midi_lo: i32,
    midi_hi: i32,
    amp_floor: f32,
    probe_score: u8,
    probe_run_frames: u32,
    probe_run_secs: f64,
    score_p25_sub: u8,
    score_clamp: (u8, u8),
    run_ratio: f64,
    run_secs_clamp: (f64, f64),
    run_frames_clamp: (u32, u32),
    note_ratio: f64,
    note_secs_clamp: (f64, f64),
    early_n_voiced: u32,
    early_note_cap: f64,
    dual_note_cap: f64,
    empty_defaults: VocalGatePolicy,
) -> VocalGatePolicy {
    if history.is_empty() {
        return empty_defaults;
    }

    let frame_dt = history_median_frame_dt(history);
    let lo = midi_lo.min(midi_hi);
    let hi = midi_lo.max(midi_hi);

    let probe_frames = midi_per_frame_for_range(history, amp_floor, lo, hi, probe_score);
    let n_voiced = probe_frames.iter().filter(|m| m.is_some()).count() as u32;

    let probe_sustained = sustained_midi_seconds(
        history,
        &probe_frames,
        probe_run_frames,
        probe_run_secs,
        frame_dt,
    );

    let max_note_secs = probe_sustained.values().copied().fold(0.0_f64, f64::max);
    let total_voiced_secs: f64 = probe_sustained.values().sum();
    let n_notes = probe_sustained.len();

    let mut scores: Vec<u8> = Vec::new();
    for (_, freqs) in history.iter() {
        let Some(f) = strongest_freq_meeting_floor(freqs.as_slice(), amp_floor) else {
            continue;
        };
        let Some((m, s)) = instant_score_for_freq(f) else {
            continue;
        };
        if m >= lo && m <= hi {
            scores.push(s);
        }
    }
    scores.sort_unstable();
    let score_p25 = scores
        .get(scores.len() / 4)
        .copied()
        .unwrap_or(32);
    let min_score = score_p25
        .saturating_sub(score_p25_sub)
        .clamp(score_clamp.0, score_clamp.1);

    let min_run_secs = if max_note_secs > 0.0 {
        (max_note_secs * run_ratio).clamp(run_secs_clamp.0, run_secs_clamp.1)
    } else {
        run_secs_clamp.0
    };
    let min_run_frames = ((min_run_secs / frame_dt).ceil() as u32)
        .clamp(run_frames_clamp.0, run_frames_clamp.1);

    let mut min_note_total_secs = if max_note_secs > 0.0 {
        (max_note_secs * note_ratio).clamp(note_secs_clamp.0, note_secs_clamp.1)
    } else {
        note_secs_clamp.0
    };
    if n_voiced < early_n_voiced {
        min_note_total_secs = min_note_total_secs.min(early_note_cap);
    }
    if total_voiced_secs > 0.0 && n_notes <= 2 {
        min_note_total_secs = min_note_total_secs.min(total_voiced_secs * dual_note_cap);
    }

    VocalGatePolicy {
        frame_dt,
        amp_floor,
        min_score,
        min_run_frames,
        min_run_secs,
        min_note_total_secs,
    }
}

/// 히트맵·SCORE: RANGE보다 많이 완화 — 짧·약한 가창도 음영에 반영.
fn heatmap_adaptive_policy(
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    sensitivity: f32,
    midi_lo: i32,
    midi_hi: i32,
) -> VocalGatePolicy {
    let amp = heatmap_measurement_floor(sensitivity);
    adaptive_vocal_policy(
        history,
        sensitivity,
        midi_lo,
        midi_hi,
        amp,
        20,
        2,
        0.08,
        18,
        (15, 38),
        0.04,
        (0.08, 0.22),
        (2, 3),
        0.06,
        (0.12, 0.42),
        50,
        0.16,
        0.55,
        VocalGatePolicy {
            frame_dt: RANGE_HIST_FRAME_DT_FALLBACK,
            amp_floor: amp,
            min_score: 18,
            min_run_frames: 2,
            min_run_secs: 0.10,
            min_note_total_secs: 0.16,
        },
    )
}

/// RANGE 칩·세로선: 히트맵보다 엄격한 적응 수준.
fn range_adaptive_policy(
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    sensitivity: f32,
    midi_lo: i32,
    midi_hi: i32,
) -> VocalGatePolicy {
    let amp = range_measurement_floor(sensitivity);
    adaptive_vocal_policy(
        history,
        sensitivity,
        midi_lo,
        midi_hi,
        amp,
        25,
        3,
        0.18,
        10,
        (24, 38),
        0.095,
        (0.22, 0.46),
        (3, 6),
        0.14,
        (0.28, 0.62),
        24,
        0.30,
        0.38,
        VocalGatePolicy {
            frame_dt: RANGE_HIST_FRAME_DT_FALLBACK,
            amp_floor: amp,
            min_score: 27,
            min_run_frames: 3,
            min_run_secs: 0.26,
            min_note_total_secs: 0.30,
        },
    )
}

fn history_median_frame_dt(history: &VecDeque<(f64, Vec<(f64, f32)>)>) -> f64 {
    if history.len() < 2 {
        return RANGE_HIST_FRAME_DT_FALLBACK;
    }
    let mut dts: Vec<f64> = history
        .iter()
        .zip(history.iter().skip(1))
        .filter_map(|((t0, _), (t1, _))| {
            let dt = t1 - t0;
            (dt.is_finite() && dt > 0.0 && dt < 2.0).then_some(dt)
        })
        .collect();
    if dts.is_empty() {
        return RANGE_HIST_FRAME_DT_FALLBACK;
    }
    dts.sort_by(|a, b| a.partial_cmp(b).unwrap_or(std::cmp::Ordering::Equal));
    dts[dts.len() / 2].max(0.05)
}

fn run_duration_secs(timestamps: &[f64], start: usize, end: usize, fallback_dt: f64) -> f64 {
    if start > end || timestamps.is_empty() {
        return 0.0;
    }
    if start == end {
        return fallback_dt;
    }
    let span = timestamps[end] - timestamps[start];
    if span.is_finite() && span > 0.0 {
        let tail = if end + 1 < timestamps.len() {
            ((timestamps[end + 1] - timestamps[end]) * 0.5).max(0.0)
        } else {
            fallback_dt * 0.5
        };
        span + tail
    } else {
        fallback_dt * (end - start + 1) as f64
    }
}

/// 프레임마다 RANGE 게이트를 통과한 MIDI (없으면 `None`).
fn midi_per_frame_for_range(
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    floor: f32,
    lo: i32,
    hi: i32,
    min_score: u8,
) -> Vec<Option<i32>> {
    history
        .iter()
        .map(|(_, freqs)| {
            let f = strongest_freq_meeting_floor(freqs.as_slice(), floor)?;
            let (m, s) = instant_score_for_freq(f)?;
            if m < lo || m > hi || s < min_score {
                return None;
            }
            Some(m)
        })
        .collect()
}

/// 연속 가창 구간 중 RANGE/히트맵에 쓸 만큼 긴 run마다 `on_run` 호출.
fn for_each_qualifying_vocal_run(
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    frames: &[Option<i32>],
    min_run_frames: u32,
    min_run_secs: f64,
    frame_dt: f64,
    mut on_run: impl FnMut(i32, usize, u32),
) {
    if history.len() != frames.len() {
        return;
    }
    let timestamps: Vec<f64> = history.iter().map(|(t, _)| *t).collect();

    let mut run_midi: Option<i32> = None;
    let mut run_start: usize = 0;
    let mut run_len: u32 = 0;

    let mut flush_run = |midi: i32, start: usize, len: u32| {
        if len < min_run_frames {
            return;
        }
        let end = start + len as usize - 1;
        let dur = run_duration_secs(&timestamps, start, end, frame_dt);
        if dur >= min_run_secs {
            on_run(midi, start, len);
        }
    };

    for (i, m) in frames.iter().enumerate() {
        match (run_midi, *m) {
            (Some(rm), Some(cm)) if rm == cm => run_len += 1,
            (Some(rm), _) => {
                flush_run(rm, run_start, run_len);
                run_midi = *m;
                run_start = i;
                run_len = if m.is_some() { 1 } else { 0 };
            }
            (None, Some(_)) => {
                run_midi = *m;
                run_start = i;
                run_len = 1;
            }
            (None, None) => {}
        }
    }
    if let Some(rm) = run_midi {
        flush_run(rm, run_start, run_len);
    }
}

/// 충분히 긴 연속 가창 구간만 음별 누적 시간(초)에 합산.
fn sustained_midi_seconds(
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    frames: &[Option<i32>],
    min_run_frames: u32,
    min_run_secs: f64,
    frame_dt: f64,
) -> HashMap<i32, f64> {
    let mut totals: HashMap<i32, f64> = HashMap::new();
    let timestamps: Vec<f64> = history.iter().map(|(t, _)| *t).collect();
    for_each_qualifying_vocal_run(
        history,
        frames,
        min_run_frames,
        min_run_secs,
        frame_dt,
        |midi, start, len| {
            let end = start + len as usize - 1;
            let dur = run_duration_secs(&timestamps, start, end, frame_dt);
            *totals.entry(midi).or_insert(0.0) += dur;
        },
    );
    totals
}

/// 히트맵(Accuracy/Coverage): 노이즈·짧은 스파이크 프레임은 `None`.
fn vocal_frames_for_heatmap(
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    frames: &[Option<i32>],
    policy: &VocalGatePolicy,
) -> Vec<Option<i32>> {
    let mut mask = vec![None; frames.len()];
    for_each_qualifying_vocal_run(
        history,
        frames,
        policy.min_run_frames,
        policy.min_run_secs,
        policy.frame_dt,
        |midi, start, len| {
            let end = start + len as usize;
            for slot in mask.iter_mut().take(end).skip(start) {
                *slot = Some(midi);
            }
        },
    );
    mask
}

/// 가장자리에 홀로 튀는 MIDI(넓은 간격 + 짧은 누적 시간) 제거.
fn trim_isolated_range_edges_secs(ms: &mut Vec<i32>, sustained: &HashMap<i32, f64>, min_total: f64) {
    const GAP: i32 = 4;
    let edge_cap = min_total * 1.05;

    while ms.len() >= 2 {
        let lo = ms[0];
        let next = ms[1];
        let c = sustained.get(&lo).copied().unwrap_or(0.0);
        if next - lo > GAP && c <= edge_cap {
            ms.remove(0);
        } else {
            break;
        }
    }
    while ms.len() >= 2 {
        let hi = *ms.last().unwrap();
        let prev = ms[ms.len() - 2];
        let c = sustained.get(&hi).copied().unwrap_or(0.0);
        if hi - prev > GAP && c <= edge_cap {
            ms.pop();
        } else {
            break;
        }
    }
}

/// RANGE 칩·세로선: RANGE 전용 연속 가창 시간만 사용 (히트맵과 무관).
fn obs_span_from_sustained_vocal(
    sustained_secs: &HashMap<i32, f64>,
    range_policy: &VocalGatePolicy,
) -> (Option<i32>, Option<i32>) {
    if sustained_secs.is_empty() {
        return (None, None);
    }

    let max_ev = sustained_secs.values().copied().fold(0.0_f64, f64::max);

    let min_total = if max_ev > 0.0 {
        let lo = 0.24_f64;
        let hi = (range_policy.min_note_total_secs * 0.95).max(lo);
        (max_ev * 0.125).clamp(lo, hi)
    } else {
        range_policy.min_note_total_secs * 0.68
    };

    let mut ms: Vec<i32> = sustained_secs
        .iter()
        .filter(|(_, sec)| **sec >= min_total)
        .map(|(m, _)| *m)
        .collect();
    ms.sort_unstable();
    if ms.is_empty() {
        return (None, None);
    }
    trim_isolated_range_edges_secs(&mut ms, sustained_secs, min_total);
    if ms.is_empty() {
        (None, None)
    } else {
        (Some(ms[0]), Some(*ms.last().unwrap()))
    }
}

/// 진폭 내림차순 `freqs`에서 `floor` 이상인 첫 피치 (Pitch Plot “strongest”와 동일 기준).
fn strongest_freq_meeting_floor(freqs: &[(f64, f32)], floor: f32) -> Option<f64> {
    for (f, amp) in freqs {
        if *f > 0.0 && f.is_finite() && *amp >= floor {
            return Some(*f);
        }
    }
    None
}

fn aggregate_history(
    history: &VecDeque<(f64, Vec<(f64, f32)>)>,
    sensitivity: f32,
    midi_lo: i32,
    midi_hi: i32,
) -> Aggregates {
    let lo = midi_lo.min(midi_hi);
    let hi = midi_lo.max(midi_hi);

    let heatmap_policy = heatmap_adaptive_policy(history, sensitivity, lo, hi);
    let range_policy = range_adaptive_policy(history, sensitivity, lo, hi);

    // Accuracy 집계: 음정이 나쁜 프레임도 평균에 포함 (min_score 게이트 없음).
    let heatmap_frames = midi_per_frame_for_range(
        history,
        heatmap_policy.amp_floor,
        lo,
        hi,
        0,
    );
    let vocal_frames = vocal_frames_for_heatmap(history, &heatmap_frames, &heatmap_policy);

    let range_frames = midi_per_frame_for_range(
        history,
        range_policy.amp_floor,
        lo,
        hi,
        range_policy.min_score,
    );

    let mut sum_session: u64 = 0;
    let mut n_session: u32 = 0;
    let mut note_scores: HashMap<i32, NoteHeatmapAgg> = HashMap::new();
    let mut min_m: Option<i32> = None;
    let mut max_m: Option<i32> = None;

    for (i, (_, freqs)) in history.iter().enumerate() {
        if vocal_frames.get(i).and_then(|x| *x).is_none() {
            continue;
        }
        let Some(f) = strongest_freq_meeting_floor(freqs.as_slice(), heatmap_policy.amp_floor)
        else {
            continue;
        };
        let Some((m, s)) = heatmap_accuracy_score_for_freq(f) else {
            continue;
        };
        if m < lo || m > hi {
            continue;
        }
        sum_session += s as u64;
        n_session += 1;
        note_scores.entry(m).or_default().push(s);
        min_m = Some(min_m.map_or(m, |x| x.min(m)));
        max_m = Some(max_m.map_or(m, |x| x.max(m)));
    }

    let session_mean = if n_session > 0 {
        Some(sum_session as f64 / f64::from(n_session))
    } else {
        None
    };

    let sustained_secs = sustained_midi_seconds(
        history,
        &range_frames,
        range_policy.min_run_frames,
        range_policy.min_run_secs,
        range_policy.frame_dt,
    );
    let (obs_lo, obs_hi) = obs_span_from_sustained_vocal(&sustained_secs, &range_policy);

    Aggregates {
        session_mean,
        note_scores,
        min_midi: min_m,
        max_midi: max_m,
        obs_lo,
        obs_hi,
    }
}

/// 재생 중에는 `playback_start_time..=playback_time` 구간만 누적한다.
/// 즉, 재생 시작 이전 히스토리는 제외하고, 시작 이후는 진행에 따라 계속 누적된다.

fn note_name_from_midi(midi: i32) -> String {
    let notes = [
        "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B",
    ];
    let note = notes[((midi % 12 + 12) % 12) as usize];
    let octave = midi / 12 - 1;
    format!("{}{}", note, octave)
}
fn main() {
    let args: Vec<String> = std::env::args().collect();
    let bytes = std::fs::read(&args[1]).unwrap();
    assert_eq!(&bytes[36..40], b"data");
    let mono: Vec<f32> = bytes[44..].chunks_exact(2)
        .map(|b| i16::from_le_bytes([b[0], b[1]]) as f32 / 32768.0).collect();
    let rate = u32::from_le_bytes(bytes[24..28].try_into().unwrap()) as f64;
    let hop = (rate * 0.025).round().max(128.0) as usize;
    let mut history = VecDeque::new();
    for start in (0..=mono.len()-2048).step_by(hop) {
        let peaks = analyze_multiple_frequencies(&mono[start..start+2048], rate, 0.00008, 0.12);
        history.push_back((start as f64 / rate, peaks));
    }
    if args[2] == "frames" {
        println!("time_s,candidates_hz_corr");
        for (t, peaks) in &history {
            println!("{:.9},{}", t, peaks.iter().map(|(f,a)| format!("{:.9}:{:.9}",f,a)).collect::<Vec<_>>().join(";"));
        }
    } else {
        let pct: f32 = args[2].parse().unwrap();
        let lo: i32 = args[3].parse().unwrap();
        let hi: i32 = args[4].parse().unwrap();
        let agg = aggregate_history(&history, sensitivity_from_percent(pct), lo, hi);
        println!("score,range_low,range_high,note,midi,count,accuracy_p25,coverage_relative");
        let max_count = agg.note_scores.values().map(|n| n.count).max().unwrap_or(1).max(1);
        let mut keys: Vec<i32> = agg.note_scores.keys().copied().collect(); keys.sort();
        for midi in keys {
            let a = &agg.note_scores[&midi];
            println!("{},{},{},{},{},{},{:.0},{:.9}",
                agg.session_mean.map(|x| format!("{:.9}", x)).unwrap_or_default(),
                agg.obs_lo.map(note_name_from_midi).unwrap_or_default(),
                agg.obs_hi.map(note_name_from_midi).unwrap_or_default(),
                note_name_from_midi(midi), midi, a.count, a.accuracy_color_score(),
                a.count as f64 / max_count as f64);
        }
    }
}
