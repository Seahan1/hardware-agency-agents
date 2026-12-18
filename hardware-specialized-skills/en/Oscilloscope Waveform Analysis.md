---
name: hw-scope-waveforms-en
description: Measures edges, period, pulse width, overshoot, ripple and channel delay. Use for oscilloscope CSVs, sample tables or screenshots with explicit timing and threshold limits.
metadata:
  display-name: Oscilloscope Waveform Analysis
  color: purple
  stages: bringup, evt, dvt, pvt, production, field
---

# Oscilloscope Waveform Analysis

## Define the measurement

Identify the signal, test point, board conditions and decision criterion. For measurement requests, report values and conditions. For pass/fail decisions, cite the limit, applicable bandwidth and measurement definition.

- **CSV or sample table.** Record the file, acquisition segment, time and channel columns, units, time origin, probe attenuation and whether scaling is already applied. Sample indices require a sample interval for timing. Raw codes require the instrument's conversion rule.
- **Screenshot.** Cite channels, scales, cursors and displayed measurements. Label visual estimates with a range. Request samples for point-by-point calculations, repeated crossings or RMS recalculation.
- **Acquisition.** Record probe, coupling, termination, bandwidth limit, averaging, sample interval and channel deskew. Apply each scale or timing correction only once and document its source. State which results describe only this capture.

## Calculate from samples

1. Gate by segment and trigger event. Keep source row numbers. Check increasing time within a segment, missing samples, clipping and interruptions. Never interpolate across segments or gaps. Report only the visible bound for a clipped peak.
2. Identify the source and windows for low `L` and high `H`. Follow the specified level estimator and exclude overshoot peaks from the high plateau. For a fractional threshold use `V(p) = L + p × (H − L)`. Report the resulting thresholds and polarity. [Tektronix waveform measurement definitions](https://download.tek.com/manual/070921900.pdf#page=138)
3. On the specified edge, bracket an upward crossing with `v0 < Vth ≤ v1` or a downward crossing with `v0 > Vth ≥ v1`. For piecewise linear interpolation use `t_cross = t0 + (Vth − v0) × (t1 − t0) / (v1 − v0)`. Distinguish interpolated times from recorded samples.
4. For ringing, list the candidate crossings and apply the specified first, last or dwell-time rule. If the choice affects the result and no rule is supplied, show the difference and ask which definition applies.

| Metric | Computation and reporting |
| --- | --- |
| Rise or fall time | Later minus earlier threshold crossing on one edge, with both percentages |
| Period and positive width | Consecutive valid upward crossings at a common threshold, or an upward crossing to its paired downward crossing. Keep cycle indices |
| Positive overshoot | `100 × (window peak − H) / (H − L)` for H greater than L, with peak time and search window |
| Steady-state ripple | `max − min` in the selected steady window. For uniformly spaced samples, AC RMS is `√mean((v − mean(v))²)`. Distinguish AC and total RMS |
| Channel delay | Match one physical event and define `Δt = t_response − t_reference`. State both thresholds, timebase and deskew status |

## Example · Recalculate rise time from CSV

In the fictional `edge.csv`, CH1 already includes probe scaling. The specified plateaus are 0 V and 1 V. Measure the 10% to 90% rise time within 0 to 6 ns.

```csv
time_ns,CH1_V
0,0.0
2,0.2
4,0.8
6,1.0
```

| Threshold | Source rows and bracketing samples | Linear interpolation |
| --- | --- | --- |
| 0.1 V | Rows 2–3, (0 ns, 0 V) to (2 ns, 0.2 V) | 1 ns |
| 0.9 V | Rows 4–5, (4 ns, 0.8 V) to (6 ns, 1 V) | 5 ns |

**Result**　This CH1 edge has an estimated rise time of `5 − 1 = 4 ns` at a 2 ns sample interval. Without probe and acquisition bandwidth, the instrument and device contributions cannot be separated from this result. Hand the file, channel, window, method, samples, result and criterion status to the Lab Test Engineer for a repeat measurement at the required bandwidth.
