import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/skill_counts.csv").head(10)

plt.figure()
plt.bar(df["skill"], df["count"])
plt.xticks(rotation=45, ha="right")
plt.title("Top 10 Requested Skills (RemoteOK - Data Analyst jobs)")
plt.tight_layout()
plt.savefig("report/top_skills.png", dpi=200)
print("Saved: report/top_skills.png")
