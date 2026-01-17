import pandas as pd

IN_PATH = "data/jobs_clean.csv"
OUT_PATH = "data/skill_counts.csv"

SKILLS = [
    "sql", "excel", "python", "power bi", "tableau", "statistics",
    "machine learning", "data visualization", "etl", "dashboard",
    "communication", "problem solving", "aws", "azure", "gcp",
    "spark", "pandas", "numpy", "r", "bigquery"
]

df = pd.read_csv(IN_PATH)
text = df["description_text"].fillna("").astype(str).str.lower()

counts = []
for s in SKILLS:
    counts.append((s, int(text.str.contains(s).sum())))

out = pd.DataFrame(counts, columns=["skill", "count"]).sort_values("count", ascending=False)
out.to_csv(OUT_PATH, index=False)

print("Saved:", OUT_PATH)
print(out.head(10).to_string(index=False))
