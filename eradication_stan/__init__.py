"""A python wrapper for cmdStan"""

from importlib.metadata import version as metadata_version

__version__ = metadata_version("eradication-stan")

from .api import api  # noqa
