from eradication_stan.run_predictions import run_predictions

import geci_test_tools as gtt
import pandas as pd


def test_run_predictions():

    output_path = "predictions.csv"
    gtt.if_exist_remove(output_path)
    seed = 42
    num_chains = 1
    obtained = run_predictions(
        model_path="tests/data/cat_eradication_for_tests",
        data_path="tests/data/data.json",
        initial_parameters="tests/data/init.json",
        output_path=output_path,
        seed=seed,
        num_chains=num_chains,
    )
    assert isinstance(obtained, pd.DataFrame)
    expected_median_N0 = 554.9094150000001
    assert obtained["N0"].median() == expected_median_N0
    num_samples = 1000
    expected_rows = num_samples * num_chains
    assert len(obtained) == expected_rows
    gtt.assert_not_exist(output_path)

    obtained = run_predictions(
        model_path="tests/data/cat_eradication_for_tests",
        data_path="tests/data/data.json",
        initial_parameters="tests/data/init.json",
        output_path=output_path,
        seed=seed,
    )
    assert isinstance(obtained, pd.DataFrame)
    expected_rows = 4000
    assert len(obtained) == expected_rows
    gtt.assert_not_exist(output_path)
