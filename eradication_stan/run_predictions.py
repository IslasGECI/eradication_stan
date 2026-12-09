import glob
import pandas as pd
from pathlib import Path
import subprocess


def run_predictions(model_path, data_path, initial_parameters, output_path, seed, num_chains=4):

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
    outputs_basename = output_path.split(".")[0]
    file_names = glob.glob(outputs_basename + "*.csv")

    predictions = concat_distributions_for_chain(file_names)
    teardown_predictions_files(file_names)
    return predictions


def concat_distributions_for_chain(file_names):
    posterior_distributions = [pd.read_csv(file, comment="#") for file in file_names]
    predictions = pd.concat(posterior_distributions)
    return predictions


def teardown_predictions_files(file_names):
    for path in file_names:
        Path(path).unlink()
