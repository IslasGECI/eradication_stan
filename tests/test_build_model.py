import pytest
import geci_test_tools as gtt


from eradication_stan.build_model import build_model


def test_build_model():
    obtained_file = "/workdir/tests/data/cat_eradication"
    stan_file = f"{obtained_file}.stan"

    gtt.if_exist_remove(obtained_file)

    build_model(stan_file)

    gtt.assert_exist(obtained_file)
    gtt.if_exist_remove(obtained_file)


def test_build_model_raises_on_bad_stan_file():
    with pytest.raises(RuntimeError, match=r"Failed to build Stan model from*"):
        build_model("/workdir/tests/data/does_not_exist.stan")
