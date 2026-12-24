# GeoSound

**GeoSound** is an experimental desktop audio environment combining mathematical sound synthesis, freeform rhythm composition, audio processing, and vocal engineering.

The project evolves from **Geometría Sonora 2.3**. Its existing mathematical and synthesis capabilities are valuable assets; they will be preserved through a measured, incremental modernization rather than discarded in a full rewrite.

## Project principles

1. **Performance before feature growth.** Every architectural change must be justified by profiling and validated against reproducible benchmarks.
2. **Preserve working DSP.** Existing synthesis and mathematical behavior must remain covered by regression tests during migration.
3. **Real-time safety.** Audio callbacks must avoid blocking I/O, UI work, model inference, unbounded allocation, and unpredictable operations.
4. **Incremental native acceleration.** Python remains the orchestration and scientific-computing layer; Rust is introduced only for measured hot paths.
5. **Reproducibility.** Dependencies, tests, benchmarks, and design decisions are documented and repeatable.
6. **Modular design.** UI, domain logic, DSP, audio I/O, and offline inference remain separate subsystems.

## Planned capabilities

- Mathematical synthesis: Fourier series, additive synthesis, geometric sonification, wavetable design.
- Rhythm and composition: orbital sequencing and a genuinely freeform rhythm canvas.
- Audio production: recording, editing, import/export, effects, and stem separation.
- Vocal engineering: pitch monitoring, pitch correction, formant processing, and vocal synthesis.
- Native DSP: selectively optimized Rust components with Python bindings.

## Technology direction

| Layer | Planned technology |
|---|---|
| Desktop UI | PySide6 |
| Interactive signal visualization | PyQtGraph |
| Application orchestration | Python |
| Scientific operations | NumPy / SciPy |
| Audio I/O | To be benchmarked; PortAudio/CPAL candidates |
| Native DSP | Rust, introduced incrementally |
| Python/Rust boundary | PyO3 + maturin, subject to benchmark |
| Stem inference | Offline CPU-first inference; runtime/model selected after memory and speed evaluation |
| Tests | pytest + DSP regression and performance tests |
| CI | GitHub Actions |

These are architectural directions, not claims that every dependency or subsystem is already implemented.

## Development status

**Current stage: Foundation and performance audit.**

The source application `geometria_sonora_2_3.py` is the baseline reference. The initial task is to capture its behavior, establish a reproducible performance baseline, and identify bottlenecks before changing the UI or audio engine.

See:

- [Architecture](ARCHITECTURE.md)
- [Roadmap](ROADMAP.md)
- [Performance methodology](PERFORMANCE.md)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## Repository layout

The target modular layout is documented in `ARCHITECTURE.md`. The repository will be populated incrementally; planned directories are not representations of completed functionality.

## Development constraints

- Do not commit recordings, generated stems, model weights, caches, build outputs, or personal audio.
- Do not add heavy ML dependencies to the core installation.
- Do not run expensive DSP or inference on the GUI thread or in the real-time audio callback.
- Do not rewrite a subsystem before measuring and defining regression tests.
- Keep user data and project assets outside the source repository.

## License

MIT. See [LICENSE](LICENSE).
