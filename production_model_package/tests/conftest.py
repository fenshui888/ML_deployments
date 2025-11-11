import sys

import pytest

from regression_model.config.core import config
from regression_model.processing.data_manager import load_dataset

sys.path.append(
    "/Users/khanalexandr/Desktop/KV_AI_JLR_12/ML_deployments/production_model_package"
)


@pytest.fixture()
def sample_input_data():
    return load_dataset(file_name=config.app_config.test_data_file)
