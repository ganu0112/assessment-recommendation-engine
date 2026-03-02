import pandas as pd

def load_and_prepare_data(path):
    df = pd.read_csv(path)
    df["combined_text"] = (
    df["core_skills"].fillna("") + " " +
    df["optional_skills"].fillna("") + " " +
    df["job_roles"] + " " +
    df["seniority"]
)
    return df