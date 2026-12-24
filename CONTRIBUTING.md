# Contributing to GeoSound

## Engineering principles

- Measure before optimizing.
- Preserve behavior through tests.
- Keep real-time and offline processing separate.
- Keep DSP independent of GUI frameworks.
- Avoid unnecessary dependencies and heavyweight default installs.
- Prefer small, reviewable changes.

## Branching

- `main`: stable and releasable.
- `develop`: integration branch.
- `feature/<name>`: focused feature work.
- `fix/<name>`: focused bug fixes.
- `perf/<name>`: measured performance work.

Use pull requests for integration into `develop`; promote tested releases to `main`.

## Commit messages

Use concise conventional prefixes, for example:
- `feat: add freeform rhythm event model`
- `fix: prevent redundant canvas FFT recomputation`
- `perf: reuse render buffers in oscillator kernel`
- `test: add pitch-tracker octave-error cases`
- `docs: record audio engine decision`

## Quality gates

Before proposing a change:
1. Run relevant unit and regression tests.
2. Run formatting and static checks configured by the project.
3. Run relevant performance tests for hot-path changes.
4. Describe audio behavior changes and include listening validation where applicable.
5. Update architecture/roadmap docs when decisions change.

## Audio callback rules

Never add file I/O, GUI calls, model inference, unbounded waits, blocking locks, or unbounded allocation to the audio callback. Any proposed exception requires explicit design review and evidence that the host callback remains safe.

## Dependencies

- Runtime dependencies must be justified and kept minimal.
- Development/test/profiling dependencies belong in optional groups.
- Large ML runtimes and model weights must not be mandatory for the core app.
- Pin or constrain versions deliberately and document platform limitations.

## Assets and licensing

Only contribute audio, presets, samples, models, and reference material that may legally be redistributed. Do not commit commercial app APKs, decompiled proprietary code, private recordings, credentials, or model weights without appropriate rights.

## Storage and environment

Keep virtual environments, caches, build outputs, datasets, and recordings outside the Ubuntu partition reserved for the user's local-AI environment. Use the designated Windows-mounted workspace after checking available space and mount state.
