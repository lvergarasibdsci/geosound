# GeoSound Architecture

**Status:** proposed target architecture, not yet implemented.  
**Baseline:** Geometría Sonora 2.3 (`geometria_sonora_2_3.py`).

## 1. Architectural objectives

- Reduce idle and active CPU/RAM consumption compared with the measured baseline.
- Preserve existing mathematical and synthesis behavior unless a deliberate change is specified.
- Isolate real-time audio from UI, filesystem, networking, and offline processing.
- Keep offline-heavy tasks (rendering, stem separation, spectral analysis) out of latency-sensitive paths.
- Enable focused testing and profiling of each subsystem.
- Introduce Rust only where profiling demonstrates a material benefit.

## 2. Proposed dependency direction

```text
             Desktop UI (PySide6 + PyQtGraph)
                         |
                 Application layer
                         |
       +-----------------+------------------+
       |                 |                  |
  Domain/model       Project I/O        Job scheduler
       |                 |                  |
       +---------- Audio orchestration -----+
                         |
       +-----------------+--------------------+
       |                 |                    |
  DSP / synthesis    Audio I/O           Offline workers
       |            (input/output)        (analysis, stems)
       |
   Python first; native Rust kernels only for measured hot paths
```

Rules:
- UI depends on application/domain interfaces, not on concrete DSP internals.
- DSP kernels do not import UI modules.
- Offline jobs communicate progress/results through bounded, thread-safe messages.
- The audio callback consumes prepared state and bounded data only.
- Project serialization must not depend on widget state.

## 3. Target repository structure

```text
src/geosound/
  app/                  # startup, dependency wiring, application services
  domain/               # projects, tracks, clips, events, parameters
  audio/
    engine/             # stream lifecycle and callback boundary
    io/                 # import, export, device discovery
    recording/          # capture and monitoring
    transport/          # clock, playhead, synchronization
  dsp/
    synthesis/          # Fourier, additive, wavetable, geometry
    effects/            # reusable processing units
    analysis/           # FFT, envelopes, spectral analysis
  rhythm/               # orbital sequencer and freeform events
  vocal/
    pitch/              # pitch detection and tracking
    correction/         # pitch/time correction
    formants/           # formant analysis and processing
    synthesis/          # vocal-derived sound design
  separation/           # offline stem-separation adapters
  ui/                   # PySide6 views, models, widgets
  workers/              # offline jobs and bounded task execution
  project/              # serialization, versioning, asset references
native/
  geosound-dsp/         # optional Rust crate and Python bindings
tests/
  unit/
  regression/
  audio/
  performance/
benchmarks/
docs/
.github/workflows/
```

Modules are introduced when their first implementation is ready; empty placeholder packages are not required.

## 4. Real-time audio contract

The audio callback must:
- Avoid disk/network access, logging, GUI calls, model inference, and blocking locks.
- Avoid unbounded queues and unpredictable work.
- Reuse preallocated buffers where practical.
- Consume immutable or safely published parameter snapshots.
- Handle underrun/status conditions without propagating exceptions to the host audio thread.
- Keep telemetry bounded and move diagnostics to a non-real-time thread.

For sample rate (f_s) and block size (N), the block deadline is (N/f_s). At 44.1 kHz and 1024 frames this is approximately 23.22 ms. Callback execution time and deadline misses must be measured under load.

## 5. Threading and task classes

| Task | Execution context |
|---|---|
| Audio callback | Host audio thread; bounded real-time-safe work |
| UI interaction and painting | GUI thread only |
| Device enumeration / file dialogs | GUI orchestration, short operations only |
| File decoding / export | Worker thread or process |
| Offline rendering / large FFT | Worker thread or process |
| Stem separation / model inference | Offline worker process, memory-limited |
| Profiling and logging | Non-real-time worker |

The application must define cancellation, progress reporting, error propagation, and resource limits for offline jobs.

## 6. Python and Rust boundary

Python remains the primary orchestration and scientific layer. Rust is not an automatic rewrite target.

A Rust kernel is justified only if:
1. A benchmark identifies a specific hot function.
2. A Python/NumPy implementation and output contract are specified.
3. The native implementation passes numerical/audio regression tests.
4. End-to-end performance improves, including data conversion and binding overhead.
5. Build complexity and memory usage remain acceptable on the supported hardware.

Candidate areas include sample-level pitch tracking, selected DSP kernels, and allocation-sensitive processing. PyO3/maturin are candidates for the binding layer, not a fixed requirement.

## 7. UI and visualization

PySide6 is the target desktop toolkit. PyQtGraph is the preferred candidate for frequently updated waveforms, pitch curves, meters, and spectrogram views. Benchmark representative scenes before committing to a migration.

UI update rates should be decoupled from audio block rate. The UI reads downsampled snapshots; it must never render every audio sample or trigger full analysis on each pointer event.

## 8. State and project model

Audio data and project metadata are separate:
- Project file: versioned, human-auditable metadata.
- Media assets: external or project-managed files with explicit paths.
- Derived data: caches that can be regenerated.
- Model weights: separately managed optional assets; never bundled into the core repository.

Every project format change needs a migration strategy and tests.

## 9. Migration strategy

1. Capture baseline tests and benchmarks for version 2.3.
2. Extract pure DSP/domain functions without behavior changes.
3. Add regression tests for each extracted subsystem.
4. Introduce project/domain model and modular packaging.
5. Add PySide6 shell and migrate views incrementally.
6. Replace or optimize audio engine components only after callback profiling.
7. Add optional Rust kernels behind stable interfaces.
8. Add recording, vocal tools, and stem separation as isolated capabilities.

## 10. Architecture decision records

Important decisions belong in `docs/adr/` with context, options, decision, consequences, and status. Revisit decisions when measurements contradict assumptions.
