from pathlib import Path
from ..path_names import DATASET_CACHE
import json
import pandas as pd
import os


def create_dataset_directory(directory_name):
    Path(DATASET_CACHE, directory_name).mkdir(parents=True, exist_ok=True)


def save_json(path, data):
    path = Path(path)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def write_tsv(path, contents):
    
    # Write a simple tsv with the datframe stuff
    empty_df = pd.DataFrame()
    for key, value in contents.items():
        empty_df[key] = value

    empty_df.to_csv(path, sep='\t', index=False)


def read_dataset_descrition(dataset_path):
    data_descrition_path = os.path.join(
        dataset_path,
        'dataset_description.json'
    )

    files_yaml_section = [{}]
    with open(data_descrition_path, "r", encoding="utf-8") as f:
        dataset_description = json.load(f)

        try:
            dataset_name = dataset_description['Name']
        except KeyError:
            raise TypeError('Dataset name not found')
        files_yaml_section[0]['Name'] = dataset_name

        try:
            dataset_version = dataset_description['BIDSVersion']
        except KeyError:
            raise TypeError('Dataset name not found')
        files_yaml_section[0]['BIDSVersion'] = dataset_version
    
    return files_yaml_section






