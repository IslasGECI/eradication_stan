# Backlog

## Features
- [ ] Agregar columna "population_size_percentile_50" a la tabla que sale de `compute_absence_table()`
## Bugs

- [ ] Replace the fixed `/workdir/temp_init.json` initial-parameters file with a per-request temporary path so concurrent population-summary requests cannot overwrite each other, and remove it on failure. Evidence: `api.py` writes it at a fixed path and deletes it only after sampling (`8d7cc34`, `ac2fb7b`).
- [ ] Align `requires-python` in `pyproject.toml` (currently `>=3.9`) with the `enum.StrEnum` usage in `api.py`, which needs Python >=3.11.
- [ ] Extend `make clean` (and ignore/runtime handling) to cover generated Stan/build and run artifacts it currently leaves behind: `cat_eradication_traps`, `cat_eradication_traps_and_cameras`, `internal_effort_captures_to_stan.json`, and generated prediction/distribution/summary CSV outputs. Evidence: `Makefile` `clean` removes only `cat_eradication`; `compute_absence_table.py` writes `internal_effort_captures_to_stan.json`; runs produce `internal_distribution*.csv`/summary outputs in `/workdir`.

## Limitations

- [ ] Remove hardcoded `/workdir` and `/opt/cmdstan` paths from `api.py`, `compute_absence_table.py`, `run_predictions.py` and `build_model.py` so the package works when installed outside the container. Evidence: `00c633e`, `8a5b5c6`, `02fd299`, `6b74c1d`.
