# GeoSound Roadmap

This roadmap is ordered by technical dependency. Features do not enter implementation until their performance, behavior, and test criteria are defined.

## Phase 0 — Foundation and baseline (current)

- [x] Create public repository.
- [x] Document initial architectural direction.
- [ ] Add original Geometría Sonora 2.3 source as a tagged/reference baseline.
- [ ] Run existing `--selftest` and record exact result.
- [ ] Capture dependency and runtime environment.
- [ ] Build reproducible CPU, RAM, callback, UI, and offline-processing benchmarks.
- [ ] Identify top bottlenecks with profiling.
- [ ] Define supported formats, audio devices, and minimum hardware.

**Exit criteria:** baseline is reproducible; known failures and bottlenecks are documented; no behavior has been silently changed.

## Phase 1 — Modular core and regression protection

- Extract pure math and DSP functions from the monolithic script.
- Define typed domain objects and stable interfaces.
- Build tests for existing synthesis, rhythm, canvas, and audio transforms.
- Introduce package metadata and optional dependency groups.
- Preserve reference renders for deterministic DSP regression where appropriate.

**Exit criteria:** extracted core passes functional and audio regression tests.

## Phase 2 — Performance remediation

- Remove redundant work from interactive paths (especially Signal Canvas rebuilds).
- Separate UI refresh from DSP recomputation.
- Preallocate callback buffers where justified.
- Remove avoidable allocations and conversions in hot paths.
- Bound worker queues and caches.
- Benchmark block sizes and device latency modes on target hardware.

**Exit criteria:** measured improvements against Phase 0 baseline, with no unacceptable audio-quality regressions.

## Phase 3 — Desktop UI modernization

- Migrate the application shell to PySide6.
- Evaluate PyQtGraph for high-frequency plots.
- Build a responsive transport and modular workspace.
- Keep UI refresh independent of audio callback cadence.

**Exit criteria:** existing workflows remain usable and regressions pass.

## Phase 4 — Rhythm composition

- Design and implement a true freeform rhythm canvas.
- Support event placement, move, resize, velocity, lanes, zoom, undo/redo, optional snap, and quantization.
- Preserve orbital rhythm as a separate view/tool.
- Define event timing and serialization independent of widgets.

**Exit criteria:** freeform editing is predictable, undoable, and tempo/sample-accurate where required.

## Phase 5 — Audio production foundation

- Recording and input monitoring.
- Device selection and latency reporting.
- Non-destructive clip editing.
- Import/export with explicit codecs and metadata behavior.
- Effect graph and automation foundations.

**Exit criteria:** stable capture/playback/export with known latency and format tests.

## Phase 6 — Vocal engineering

- Real-time pitch monitor with confidence and octave-error handling.
- Pitch curve and note/cents display.
- Scale-aware pitch correction.
- Time-preserving pitch shifting and formant-aware processing.
- Vocal effects rack.

**Exit criteria:** measured tracking latency, pitch error, CPU cost, and listening tests.

## Phase 7 — Stem separation

- Compare model/runtime/license requirements.
- CPU-first offline inference profile and memory cap.
- Progress, cancellation, output validation, and separate stem export.
- Avoid downloading model weights during core installation.

**Exit criteria:** acceptable quality/runtime/RAM trade-off on target machine and documented model provenance/license.

## Phase 8 — Vocal synthesis and advanced sound design

- Granular processing.
- Formant and spectral manipulation.
- Vocal-derived wavetable/resynthesis workflows.
- Vocoder and additional synthesis methods after feasibility tests.

**Exit criteria:** each processor has defined controls, audio-quality tests, and CPU/memory benchmarks.

## Release gates

A release candidate must:
- Pass automated tests.
- Pass DSP/audio regression tests.
- Report performance versus the Phase 0 baseline.
- Document known limitations.
- Preserve project compatibility or provide migrations.
- Include no user recordings, secrets, caches, binaries, or model weights.
