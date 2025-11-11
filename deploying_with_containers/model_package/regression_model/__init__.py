import logging
import sys

from regression_model.config.core import PACKAGE_ROOT, config

sys.path.append(
    "/Users/khanalexandr/Desktop/KV_AI_JLR_12/ML_deployments/production_model_package"
)

logging.getLogger(config.app_config.package_name).addHandler(logging.NullHandler())

with open(PACKAGE_ROOT / "VERSION") as version_file:
    __version__ = version_file.read().strip()
