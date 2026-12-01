import pandas as pd

from eradication_stan.compute_absence_table import (
    compute_absence_table,
    compute_posterior_distribution_for_traps_effort_and_captures,
    compute_posterior_distribution_for_traps_and_cameras_effort_and_captures,
    compute_absence_row,
)

traps_effort_captures_df = pd.read_csv("tests/data/esfuerzo_capturas_mensuales_gatos_socorro.csv")
initial_parameters_path = "tests/data/init.json"
model_file = "cat_eradication_traps"


def test_compute_absence_table():
    months_to_iterate = 10
    obtained = compute_absence_table(
        traps_effort_captures_df, months_to_iterate, initial_parameters_path, model_file
    )
    assert isinstance(obtained, pd.DataFrame)
    expected_shape = (months_to_iterate + len(traps_effort_captures_df), 5)
    assert obtained.shape == expected_shape
    last_date_from_raw_data = pd.to_datetime(traps_effort_captures_df.Fecha.iloc[-1])
    obtained_last_date = pd.to_datetime(obtained.Fecha.iloc[-1])
    assert obtained_last_date > last_date_from_raw_data
    assert all(isinstance(value, str) for value in obtained["Fecha"].values)


def test_compute_posterior_distribution():
    obtained = compute_posterior_distribution_for_traps_effort_and_captures(
        traps_effort_captures_df, initial_parameters_path, model_file
    )
    expected_rows = 1000
    assert len(obtained) == expected_rows
    expected_population_columns = 13
    obtained_population_columns = len(
        [column for column in obtained.columns if column.startswith("N.")]
    )
    assert obtained_population_columns == expected_population_columns


def test_compute_posterior_distribution_for_traps_and_cameras_effort_and_captures():
    cameras_effort_captures_df = pd.read_csv("tests/data/cameras_effort_and_detections.csv")
    model_file = "cat_eradication_traps_and_cameras"
    obtained = compute_posterior_distribution_for_traps_and_cameras_effort_and_captures(
        traps_effort_captures_df, cameras_effort_captures_df, initial_parameters_path, model_file
    )
    expected_rows = 1000
    assert len(obtained) == expected_rows
    expected_columns = set(["traps_q", "cameras_q"])
    obtained_columns = set(obtained.columns)
    assert obtained_columns > expected_columns


def test_compute_absence_row():
    obtained = compute_absence_row(traps_effort_captures_df, initial_parameters_path, model_file)
    expected_columns = set(
        ["Fecha", "Esfuerzo", "Capturas", "population_size_percentile_95", "extinct_probability"]
    )
    assert set(obtained.keys()) == expected_columns
    assert isinstance(obtained, dict)
