# Public interface

### POST /write_eradication_bayesian_model_results/

Runs the cat-eradication analysis on capture and survey-effort records and returns the sampled results.

Parameters
- `data_path`: uploaded JSON file holding `T`, `capturas` and `esfuerzo`.
- `initial_parameters_path`: uploaded JSON file holding starting values `N0`, `r` and `q`.

Returns
- JSON array of result records, including `N0`, `r`, `q`, `is_extinct`, `E_critical`, `is_progress`, `is_progress_from_births` and `n_birth`.

Notes
- Deprecated. Use `/compute_population_summary_of_captures_and_recruitment_model_for_traps/` instead. Responses include `Deprecation: true`.

### POST /compute_population_summary_of_captures_and_recruitment_model_for_traps/

Summarises the capture–recruitment model fitted to monthly trap-survey records.

Parameters
- `traps_file`: uploaded CSV file holding `Esfuerzo`, `Capturas` and `Fecha`.
- `initial_parameters_path`: uploaded JSON file holding starting values `N0`, `r` and `traps_q`.

Returns
- JSON object with `critical_effort`, `N0`, `r`, `traps_q` and `time_series` (per-period population size, captures and effort).

### POST /compute_population_summary_of_captures_and_recruitment_model_for_cameras_and_traps/

Summarises the capture–recruitment model fitted to paired monthly trap-survey and camera-detection records.

Parameters
- `traps_file`: uploaded CSV file holding `Esfuerzo`, `Capturas` and `Fecha`.
- `cameras_file`: uploaded CSV file holding camera effort and detections.
- `initial_parameters_path`: uploaded JSON file holding starting values `N0`, `r`, `traps_q` and `cameras_q`.

Returns
- JSON object with `critical_effort`, `N0`, `r`, `traps_q`, `cameras_q` and `time_series` (per-period population size, captures, effort and `Detections`).

### POST /compute_eradication_bayesian_model_results/

Runs the cat-eradication analysis on trap survey records, optionally with camera detections, and returns the sampled results.

Parameters
- `data_path`: uploaded JSON file holding `T`, `captures` and `traps_effort`; `detections` and `cameras_effort` are also required when `model_type` is `traps-and-cameras`.
- `initial_parameters_path`: uploaded JSON file holding starting values `N0`, `r` and `traps_q`; `cameras_q` is also required when `model_type` is `traps-and-cameras`.
- `model_type`: form field selecting the analysis: `traps` or `traps-and-cameras`.

Returns
- JSON array of result records, including `N0`, `r`, `traps_q`, `is_extinct`, `E_critical`, `is_progress`, `is_progress_from_births` and `n_birth`; `cameras_q` is included for `traps-and-cameras`.

Notes
- Deprecated. Use the traps or cameras-and-traps population-summary endpoints instead. Responses include `Deprecation: true`.

### POST /compute_absence_probability_table/

Projects monthly trap-survey records and returns a table of future absence estimates.

Parameters
- `data_path`: uploaded CSV file holding `Fecha`, `Esfuerzo` and `Capturas`.
- `initial_parameters_path`: uploaded JSON file holding starting values `N0`, `r` and `traps_q`.
- `months_to_iterate`: form field giving the number of future months to project.

Returns
- JSON array with `Fecha`, `Esfuerzo`, `Capturas`, `population_size_percentile_95` and `extinct_probability`.
