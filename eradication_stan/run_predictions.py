import pandas as pd
from pathlib import Path
import subprocess


def run_predictions(model_path, data_path, initial_parameters, output_path):
    seed = 42
    return xxrun_predictions(model_path, data_path, initial_parameters, output_path, seed)


def xxrun_predictions(model_path, data_path, initial_parameters, output_path, seed):

    command = [
        f"/workdir/{model_path}",
        "sample",
        "data",
        f"file={data_path}",
        f"init={initial_parameters}",
        "output",
        f"file={output_path}",
        "random",
        f"seed={seed}",
    ]
    subprocess.run(command)
    predictions = pd.read_csv(output_path, comment="#")
    Path(str(output_path)).unlink()
    return predictions
