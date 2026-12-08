from eradication_stan.build_model import build_model
from eradication_stan.run_predictions import run_predictions
from eradication_stan.compute_absence_table import (
    compute_absence_table,
    compute_posterior_distribution_for_traps_effort_and_captures,
    compute_posterior_distribution_for_traps_and_cameras_effort_and_captures,
)

from enum import StrEnum
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
from pathlib import Path
import pandas as pd
from io import BytesIO
from cat_data_tools import (
    compute_posterior_summary_for_cameras_and_traps,
    compute_posterior_summary_for_traps,
)

api = FastAPI()


@api.post("/compute_population_summary_of_captures_and_recruitment_model_for_traps")
async def api_compute_population_summary_of_captures_and_recruitment_model_for_traps(
    traps_file: UploadFile = File(...),
    initial_parameters_path: UploadFile = File(...),
):
    traps_effort_captures_df = await read_csv_buffer(traps_file)

    internal_initial_parameters_path = await write_internal_initial_parameters(
        initial_parameters_path
    )
    predictions = compute_posterior_distribution_for_traps_effort_and_captures(
        traps_effort_captures_df, internal_initial_parameters_path, "cat_eradication_traps"
    )

    summary = compute_posterior_summary_for_traps(predictions, traps_effort_captures_df)
    _delete_uploaded_files(traps_file.filename, internal_initial_parameters_path)

    return JSONResponse(content=summary)


async def write_internal_initial_parameters(initial_parameters_path):
    content = await initial_parameters_path.read()
    internal_initial_parameters_path = "/workdir/temp_init.json"
    with open(internal_initial_parameters_path, "wb") as f:
        f.write(content)
    return internal_initial_parameters_path


@api.post("/compute_population_summary_of_captures_and_recruitment_model_for_cameras_and_traps")
async def api_compute_population_summary_of_captures_and_recruitment_model_for_cameras_and_traps(
    traps_file: UploadFile = File(...),
    cameras_file: UploadFile = File(...),
    initial_parameters_path: UploadFile = File(...),
):
    traps_effort_captures_df = await read_csv_buffer(traps_file)
    cameras_effort_captures_df = await read_csv_buffer(cameras_file)

    internal_initial_parameters_path = await write_internal_initial_parameters(
        initial_parameters_path
    )
    predictions = compute_posterior_distribution_for_traps_and_cameras_effort_and_captures(
        traps_effort_captures_df,
        cameras_effort_captures_df,
        internal_initial_parameters_path,
        "cat_eradication_traps_and_cameras",
    )

    summary = compute_posterior_summary_for_cameras_and_traps(
        predictions, traps_effort_captures_df, cameras_effort_captures_df
    )
    _delete_uploaded_files(traps_file.filename, internal_initial_parameters_path)

    return JSONResponse(content=summary)


@api.post("/compute_absence_probability_table")
async def api_compute_absence_probability_table(
    data_path: UploadFile = File(...),
    initial_parameters_path: UploadFile = File(...),
    months_to_iterate: int = Form(...),
):
    await write_uploaded_file(initial_parameters_path)

    traps_effort_captures_buffer = BytesIO(await data_path.read())
    data_df = pd.read_csv(traps_effort_captures_buffer)
    initial_parameters_filename = initial_parameters_path.filename
    model_file = "cat_eradication_traps"
    table_df = compute_absence_table(
        data_df, months_to_iterate, initial_parameters_filename, model_file
    )
    _delete_uploaded_files(data_path.filename, initial_parameters_filename)

    return JSONResponse(content=table_df.to_dict(orient="records"))


async def read_csv_buffer(traps_file):
    traps_effort_captures_buffer = BytesIO(await traps_file.read())
    traps_effort_captures_df = pd.read_csv(traps_effort_captures_buffer)
    return traps_effort_captures_df


@api.post(
    "/write_eradication_bayesian_model_results",
    deprecated=True,
    summary="This endpoint is deprecated. Use compute_population_summary_of_captures_and_recruitment_model_for_traps instead.",
)
async def api_write_eradication_bayesian_model_results(
    data_path: UploadFile = File(...), initial_parameters_path: UploadFile = File(...)
):
    stan_file = "/workdir/cat_eradication.stan"
    build_model(stan_file)

    await write_uploaded_file(data_path)
    await write_uploaded_file(initial_parameters_path)

    data_filename = data_path.filename
    initial_parameters_filename = initial_parameters_path.filename
    model_path = "cat_eradication"
    output_path = "api_predictions.csv"
    seed = 42
    predictions = run_predictions(
        model_path=model_path,
        data_path=data_filename,
        initial_parameters=initial_parameters_filename,
        output_path=output_path,
        seed=seed,
    )

    _delete_uploaded_files(data_filename, initial_parameters_filename)

    return JSONResponse(
        content=predictions.to_dict(orient="records"), headers={"Deprecation": "true"}
    )


class ModelName(StrEnum):
    traps = "traps"
    traps_and_cameras = "traps-and-cameras"


@api.post(
    "/compute_eradication_bayesian_model_results",
    deprecated=True,
    summary="This endpoint is deprecated. Use compute_population_summary_of_captures_and_recruitment_model_for_traps or compute_population_summary_of_captures_and_recruitment_model_for_cameras_and_traps instead.",
)
async def api_compute_eradication_bayesian_model_results(
    data_path: UploadFile = File(...),
    initial_parameters_path: UploadFile = File(...),
    model_type: ModelName = Form(...),
):
    model_executables = {
        "traps": "cat_eradication_traps",
        "traps-and-cameras": "cat_eradication_traps_and_cameras",
    }
    model_executable = model_executables[model_type]
    await select_model(model_executable)
    await write_uploaded_file(data_path)
    await write_uploaded_file(initial_parameters_path)

    data_filename = data_path.filename
    initial_parameters_filename = initial_parameters_path.filename
    output_path = "api_predictions.csv"
    seed = 42
    predictions = run_predictions(
        model_path=model_executable,
        data_path=data_filename,
        initial_parameters=initial_parameters_filename,
        output_path=output_path,
        seed=seed,
    )

    _delete_uploaded_files(data_filename, initial_parameters_filename)

    return JSONResponse(
        content=predictions.to_dict(orient="records"), headers={"Deprecation": "true"}
    )


async def select_model(model_file):
    stan_file = f"/workdir/{model_file}.stan"
    build_model(stan_file)


async def write_uploaded_file(data_path):
    content = await data_path.read()
    with open(data_path.filename, "wb") as f:
        f.write(content)


def _delete_uploaded_files(data_filename, initial_parameters_filename):
    Path(str(data_filename)).unlink(missing_ok=True)
    Path(str(initial_parameters_filename)).unlink(missing_ok=True)
