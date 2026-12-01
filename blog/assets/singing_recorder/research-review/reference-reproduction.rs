fn cents_from_freq_f64(freq: f64) -> Option<f64> {
    if !(freq.is_finite() && freq > 0.0) {
        return None;
    }
    let midi_f = 12.0 * (freq / 440.0).log2() + 69.0;
    if !midi_f.is_finite() {
        return None;
    }
    Some((midi_f - midi_f.round()) * 100.0)
}
fn main() {
    let input = std::fs::read_to_string(std::env::args().nth(1).unwrap()).unwrap();
    println!("case_id,target_hz,produced_hz,target_error_cents,nearest_note_error_cents");
    for line in input.lines().skip(1) {
        let cols: Vec<&str> = line.split(',').collect();
        let target: f64 = cols[1].parse().unwrap();
        let produced: f64 = cols[2].parse().unwrap();
        println!("{},{:.9},{:.9},{:.9},{:.9}", cols[0], target, produced,
            1200.0 * (produced / target).log2(), cents_from_freq_f64(produced).unwrap());
    }
}
