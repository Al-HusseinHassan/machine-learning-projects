from config import PROJECTS_PATH
import pandas as pd
import os
from huggingface_hub import list_repo_files
import streamlit as st
from core.asset_loader import download_asset

def get_datasets_path():
    datasets_path = {}
    projects_names = os.listdir(PROJECTS_PATH)
    hf_files_paths = list_repo_files(
        st.secrets["HF_REPO_ID"],
        repo_type="dataset",
        token=st.secrets["HF_TOKEN"])
    for project_name in projects_names:
        project_prefix = f"machine-learning-projects-assets/{project_name}/"
        for hf_project_file in hf_files_paths:
            if not hf_project_file.startswith(project_prefix):
                continue
            if not hf_project_file.endswith(".csv"):
                continue

            # Keep only files directly in the project folder, not subfolders
            relative_path = hf_project_file[len(project_prefix):]
            if "/" not in relative_path:
                datasets_path[project_name] = hf_project_file
                break
    return datasets_path

def get_data(path: str, progress_bar) -> pd.DataFrame:
    dataset_path = download_asset(path, progress_bar)
    return pd.read_csv(dataset_path)