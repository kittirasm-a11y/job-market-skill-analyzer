import pandas as pd
import re

IN_PATH = "data/jobs_remoteok.csv"
OUT_PATH = "data/jobs_clean.csv"

df = pd.read_csv(IN_PATH)

# Ensure columns exist
for col in ["job_title", "company", "location", "job_url", "description_text"]:
    if col not in df.columns:
        df[col] = ""

# Basic cleaning
df["job_title"] = df["job_title"].fillna("").astype(str).str.strip()
df["company"] = df["company"].fillna("").astype(str).str.strip()
df["location"] = df["location"].fillna("").astype(str).str.strip()
df["job_url"] = df["job_url"].fillna("").astype(str).str.strip()

df["description_text"] = df["description_text"].fillna("").astype(str)
df["description_text"] = df["description_text"].str.replace(r"\s+", " ", regex=True).str.strip()

# Drop duplicates by URL (or title+company if url missing)
df = df.drop_duplicates(subset=["job_url"], keep="first")

# Remove extremely short descriptions (broken entries)
df = df[df["description_text"].str.len() >= 200]

df.to_csv(OUT_PATH, index=False)
print("Saved:", OUT_PATH, "| rows:", len(df))
