from scripts.it_generation.it_object import it_yaml
from scripts.path_names import DATASET_YAMLS
from pathlib import Path


def test_directory_exitance():
    yaml_full_name = os.path.dirname(DATASET_YAMLS, 'first_example.yaml')
    with it_yaml(yaml_full_name) as dataset_dir:
        print(dataset_dir)
    
    