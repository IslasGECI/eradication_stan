import json
import numpy as np
import pandas as pd

from cat_data_tools import (
    transform_effort_captures_to_dict,
    transform_effort_and_captures_from_cameras_and_traps_to_dict,
)
from eradication_stan.run_predictions import xxrun_predictions
from eradication_stan.build_model import build_model


def compute_absence_table(
    traps_effort_captures_df, months_to_iterate, initial_parameters_filename, model_file
):
    traps_effort_captures_df_copy = traps_effort_captures_df.copy()
    first_part_dataframe = compute_absence_table_from_current_data(
        traps_effort_captures_df, initial_parameters_filename, model_file
    )

    median_effort = traps_effort_captures_df_copy["Esfuerzo"].median()
    table_columns = [
        "Fecha",
        "Esfuerzo",
        "Capturas",
        "population_size_percentile_95",
        "extinct_probability",
    ]

    table = pd.DataFrame(columns=table_columns)
    first_absence_row = compute_absence_row(
        traps_effort_captures_df_copy, initial_parameters_filename, model_file
    )
    effort = traps_effort_captures_df_copy["Esfuerzo"].quantile(0.75)
    append_planned_captures_row(traps_effort_captures_df_copy, first_absence_row, effort)

    for _ in range(months_to_iterate):
        new_row = compute_absence_row(
            traps_effort_captures_df_copy, initial_parameters_filename, model_file
        )
        table.loc[len(table)] = new_row
        append_zero_captures_row(traps_effort_captures_df_copy, median_effort)
    full_table = pd.concat([first_part_dataframe, table])
    full_table.Fecha = full_table.Fecha.astype(str)
    return full_table


def append_planned_captures_row(traps_effort_captures_df_copy, first_absence_row, effort):
    captures = np.floor(first_absence_row["population_size_percentile_95"])
    append_next_effort_captures_row(traps_effort_captures_df_copy, captures, effort)


def append_zero_captures_row(traps_effort_captures_df_copy, effort):
    captures = 0
    append_next_effort_captures_row(traps_effort_captures_df_copy, captures, effort)


def append_next_effort_captures_row(traps_effort_captures_df_copy, captures, effort_row):
    effort = int(effort_row)
    traps_effort_captures_df_copy["Fecha"] = pd.to_datetime(traps_effort_captures_df_copy["Fecha"])
    next_month = traps_effort_captures_df_copy["Fecha"].max() + pd.DateOffset(months=1)
    new_row = {
        "Fecha": next_month,
        "Esfuerzo": effort,
        "Capturas": captures,
    }
    traps_effort_captures_df_copy.loc[len(traps_effort_captures_df_copy)] = new_row


def compute_absence_table_from_current_data(
    traps_effort_captures_df, initial_parameters_filename, model_file
):
    posterior = compute_posterior_distribution_for_traps_effort_and_captures(
        traps_effort_captures_df, initial_parameters_filename, model_file
    )
    population_size_columns = extract_population_size_columns(posterior)
    first_part_table = {
        "Fecha": pd.to_datetime(traps_effort_captures_df.Fecha),
        "Esfuerzo": traps_effort_captures_df.Esfuerzo,
        "Capturas": traps_effort_captures_df.Capturas,
        "population_size_percentile_95": [
            posterior[column].quantile(0.95) for column in population_size_columns
        ],
        "extinct_probability": [
            sum(posterior[column] < 1) / len(posterior) for column in population_size_columns
        ],
    }
    first_part_dataframe = pd.DataFrame.from_dict(first_part_table)
    return first_part_dataframe


def compute_absence_row(traps_effort_captures_df, initial_parameters_filename, model_file):
    posterior = compute_posterior_distribution_for_traps_effort_and_captures(
        traps_effort_captures_df, initial_parameters_filename, model_file
    )
    population_size_columns = extract_population_size_columns(posterior)
    last_population_size_column = population_size_columns[-1]
    population_size_percentile_95 = posterior[last_population_size_column].quantile(0.95)
    extinct_probability = sum(posterior["is_extinct"]) / len(posterior)
    new_row = {
        "Fecha": pd.to_datetime(traps_effort_captures_df.Fecha.iloc[-1]),
        "Esfuerzo": traps_effort_captures_df.Esfuerzo.iloc[-1],
        "Capturas": traps_effort_captures_df.Capturas.iloc[-1],
        "population_size_percentile_95": population_size_percentile_95,
        "extinct_probability": extinct_probability,
    }
    return new_row


def extract_population_size_columns(df):
    return [column for column in df.columns if column.startswith("N.")]


def compute_posterior_distribution_for_traps_effort_and_captures(
    traps_effort_captures_df, initial_parameters_filename, model_file
):
    effort_captures_dict = transform_effort_captures_to_dict(
        traps_effort_captures_df, effort="traps_effort", captures="captures"
    )
    return compute_posterior_distribution_from_dict(
        initial_parameters_filename, model_file, effort_captures_dict
    )


def compute_posterior_distribution_for_traps_and_cameras_effort_and_captures(
    traps_effort_captures_df, cameras_effort_captures_df, initial_parameters_filename, model_file
):
    effort_captures_dict = transform_effort_and_captures_from_cameras_and_traps_to_dict(
        traps_effort_captures_df, cameras_effort_captures_df
    )
    return compute_posterior_distribution_from_dict(
        initial_parameters_filename, model_file, effort_captures_dict
    )


def compute_posterior_distribution_from_dict(
    initial_parameters_filename, model_file, effort_captures_dict
):
    internal_json_path = "internal_effort_captures_to_stan.json"
    write_json(effort_captures_dict, internal_json_path)

    output_path = "internal_distribution.csv"

    stan_file = f"/workdir/{model_file}.stan"
    build_model(stan_file)
    seed = 42
    predictions = xxrun_predictions(
        model_path=model_file,
        data_path=internal_json_path,
        initial_parameters=initial_parameters_filename,
        output_path=output_path,
        seed=seed,
    )
    return predictions


def write_json(data, file_path):
    json_str = json.dumps(data, indent=4)
    with open(file_path, "w") as f:
        f.write(json_str)
