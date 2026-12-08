# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

### Changed
- All analyses now use a fixed random seed, so repeated requests with the same inputs return identical samples.

### Deprecated

### Fixed

### Removed

## [0.4.0] - 2026-12-02

### Added
- `POST /compute_population_summary_of_captures_and_recruitment_model_for_traps` returns a posterior summary for monthly trap-effort and capture records, including `N0`, `r`, `traps_q`, `critical_effort` and a population time series.
- `POST /compute_population_summary_of_captures_and_recruitment_model_for_cameras_and_traps` returns a posterior summary from separate trap and camera CSV files, including `N0`, `r`, `traps_q`, `cameras_q`, `critical_effort` and a combined population time series.
- `POST /compute_absence_probability_table` projects monthly trap-effort and capture records into a future absence table with 95th-percentile population size and extinction probability.

### Deprecated
- `POST /write_eradication_bayesian_model_results` is deprecated; use `POST /compute_population_summary_of_captures_and_recruitment_model_for_traps` instead. Responses include `Deprecation: true`.
- `POST /compute_eradication_bayesian_model_results` is deprecated; use the traps or cameras-and-traps population summary endpoints instead. Responses include `Deprecation: true`.

### Fixed
- The trap and legacy eradication models now treat two consecutive zero-capture periods with effort above 2000 and population below one as extinction, while keeping at least one individual alive when survey effort is low.
- `build_model()` now raises `RuntimeError` when a Stan model fails to build instead of ignoring the compilation failure.

## [0.3.0] - 2026-11-19

### Added
- `POST /compute_eradication_bayesian_model_results` accepts trap survey data with a `model_type` of `traps` or `traps-and-cameras` and returns eradication-model results, including `cameras_q` for the latter.

### Changed
- `POST /write_eradication_bayesian_model_results` now returns `E_critical`, `is_progress`, `is_progress_from_births` and `n_birth` instead of `prob_extinction`, using growth-rate bounds `r` between `5e-2` and `1` and the prior `normal(0.08, 0.03)`.

## [0.2.0] - 2026-02-19
### Added
- First working version of `write_eradication_bayesian_model_results`

## [0.1.0] - 2026-02-18
### Added
- First dummy entrypoint `write_eradication_bayesian_model_results`

[unreleased]: https://github.com/IslasGECI/eradication_stan/compare/v0.4.0...HEAD
[0.4.0]: https://github.com/IslasGECI/eradication_stan/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/IslasGECI/eradication_stan/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/IslasGECI/eradication_stan/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/IslasGECI/eradication_stan/releases/tag/v0.1.0
