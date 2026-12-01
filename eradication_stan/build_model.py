import subprocess


def build_model(stan_file):
    stan_basename = stan_file.split(".")[0]
    try:
        result = subprocess.run(["make", stan_basename], cwd="/opt/cmdstan", check=True)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Failed to build Stan model from {stan_file}") from e
    return result.returncode
