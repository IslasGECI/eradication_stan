import pandas as pd
from pathlib import Path
import subprocess


def run_predictions(model_path, data_path, initial_parameters, output_path, seed, num_chains):

    command = [
        f"/workdir/{model_path}",
        "sample",
        f"num_chains={num_chains}",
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
