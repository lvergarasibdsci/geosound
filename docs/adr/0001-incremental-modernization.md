# ADR 0001: Incremental modernization

- **Status:** Accepted
- **Date:** 2026-12-24

## Context

Geometría Sonora 2.3 contains valuable mathematical and synthesis behavior, but is implemented as a large Python/Tkinter module. The user reports high resource consumption. A complete rewrite would create broad regression risk and would not identify which components actually need optimization.

## Decision

Modernize incrementally:
- Preserve the original application as the behavioral reference.
- Establish functional and performance baselines.
- Extract and test pure domain/DSP components.
- Introduce PySide6 and a faster plotting layer incrementally.
- Profile before implementing native Rust kernels.
- Keep expensive offline work outside the real-time audio path.

## Consequences

Benefits include localized regressions, measurable performance claims, preservation of existing synthesis behavior, and optional native acceleration behind stable interfaces.

Trade-offs include a transition period with compatibility adapters and a longer foundation phase than a full rewrite.

## Rejected alternative

A one-step rewrite of the application in Rust was rejected because profiling has not established the hot paths and the existing feature set needs regression protection.
