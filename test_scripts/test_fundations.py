from scripts.it_generation.it_object import it_yaml
from scripts.path_names import TEST_YAMLS
import os
import json


def test_directory_exitance():
    yaml_full_name = os.path.join(TEST_YAMLS, 'first_example.yaml')
    with it_yaml(yaml_full_name) as dataset_dir:

        iter_res = sorted(p for p in dataset_dir.iterdir())

        assert 'dataset_description.json' == iter_res[0].name
        assert 'participants.tsv' == iter_res[1].name
        assert 'sub-01' == iter_res[2].name

        with open(iter_res[0], encoding="utf-8") as f:
            data = json.load(f)

            assert data['Name'] == 'test'
            assert data['BIDSVersion'] == '1.10.0'


def test_directory_exitance():
    yaml_full_name = os.path.join(TEST_YAMLS, 'first_example.yaml')
    with it_yaml(yaml_full_name) as dataset_dir:
        pass
        
    
