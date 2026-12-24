# Performance Protocol

## 1. Purpose

This document defines how GeoSound measures resource use and latency. No performance improvement is claimed until the same test is run against the baseline and the candidate build under comparable conditions.

## 2. Baseline environment record

Record at minimum:
- OS and kernel.
- CPU model and logical/physical cores.
- RAM.
- GPU and driver (where relevant).
- Python and package versions.
- Audio backend, device, sample rate, block size, and latency mode.
- Power profile and whether the machine is on battery or AC.
- Background load and thermal state.

The user's previously reported machine configuration is useful context, but it must be re-captured on the actual benchmark date rather than treated as current ground truth.

## 3. Measurements

| Metric | Method | Notes |
|---|---|---|
| Startup time | repeated cold/warm launches | separate import and GUI initialization if possible |
| Idle CPU | process CPU time over a fixed interval | report average and distribution |
| Active CPU | process CPU time during repeatable workload | normalize by wall time |
| RSS memory | process RSS over time | report baseline, peak, and steady state |
| Python allocations | tracemalloc snapshots | does not include all native allocations |
| Callback duration | bounded telemetry outside callback | report p50/p95/p99/max |
| Deadline misses | audio backend status/underruns | report counts per workload |
| UI responsiveness | event-to-paint timing or scripted interaction | separate from DSP time |
| Offline processing | wall time and peak RSS | fixed input file, duration, SR, and operation |
| Render fidelity | numerical and listening regression | include clipping, noise, and spectral checks |

## 4. Audio deadline

For sample rate (f_s) and block size (N):

`T_block = N / f_s`

Example: 1024 frames at 44,100 Hz gives approximately 23.22 ms. This is an illustrative budget; actual host/device behavior and configured buffering must also be recorded.

A callback should have substantial headroom below its deadline. Report execution-time distributions, not only the average.

## 5. Benchmark workload suite

Use deterministic synthetic signals and fixed, legally usable test assets.

1. Idle application for a fixed duration.
2. Fourier synthesis playback.
3. Additive synthesis at representative component counts.
4. Wavetable/unison playback.
5. Rhythm playback at representative event density.
6. Signal Canvas pointer-drag/edit workload.
7. Import and analyze a fixed audio clip.
8. Export a fixed render.
9. Long-running playback soak test.
10. Concurrent UI interaction during playback.

Document sample rate, channels, duration, block size, and exact command for every test.

## 6. Profiling tools

Candidate tools:
- `cProfile` for Python call-level profiling.
- `pyinstrument` for sampled Python profiling (optional).
- `tracemalloc` for Python allocation analysis.
- `psutil` for process CPU/RSS telemetry.
- `pytest-benchmark` or a small controlled benchmark harness for repeatable function timing.
- Native profilers only when a native bottleneck is established.

Tools must be installed in the project environment, not globally, and optional profiling dependencies must not become runtime dependencies.

## 7. Acceptance criteria

Before a change, record baseline values. For each optimization:
- Run the same test conditions.
- Report medians and dispersion across repeated trials.
- Note warm-up and cache behavior.
- Include end-to-end cost, not only kernel microbenchmarks.
- Verify audio correctness and no new xruns/underruns.
- Reject optimizations that trade a small CPU improvement for audible artifacts or unstable latency.

Numerical thresholds will be established after Phase 0 measurements and based on hardware capability and intended workload.

## 8. Reporting template

| Build/commit | Workload | SR/block | CPU | RSS peak | Callback p99 | Underruns | Audio regression |
|---|---|---|---:|---:|---:|---:|---|
| Baseline | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| Candidate | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

## 9. Data and privacy

Do not commit private recordings or personal projects. Use generated signals or assets with verified redistribution rights. Benchmarks should report aggregate metrics only; do not upload raw audio or machine-identifying logs unless explicitly intended.
