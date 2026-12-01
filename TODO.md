# Backlog

- [ ] Explore the benefits of return JSONResponse on each endpoint
## Features
- [ ] Agregar columna "population_size_percentile_50" a la tabla que sale de `compute_absence_table()`
## Bugs

## Limitations

- [ ] Remove hardcoded `/workdir` and `/opt/cmdstan` paths from `api.py`, `compute_absence_table.py`, `run_predictions.py` and `build_model.py` so the package works when installed outside the container. Evidence: `00c633e`, `8a5b5c6`, `02fd299`, `6b74c1d`.
