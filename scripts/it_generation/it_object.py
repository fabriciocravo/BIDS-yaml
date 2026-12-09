import tempfile
from pathlib import Path
from contextlib import contextmanager
from scripts.dataset_generation.yaml_converter import convert_yaml_to_dataset
import os


@contextmanager
def it_yaml(yaml_full_name):

    yaml_full_name = Path(yaml_full_name)
    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp)

        yaml_file = yaml_full_name.name
        yaml_dir = yaml_full_name.parent
        workdir = convert_yaml_to_dataset(
            yaml_file=yaml_file,
            full_path=yaml_dir,
            dataset_path=workdir
        )

        yield workdir
