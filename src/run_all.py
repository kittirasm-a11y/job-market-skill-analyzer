import subprocess, sys

steps = [
    ["python", "src/scrape_remoteok.py"],
    ["python", "src/clean.py"],
    ["python", "src/skills.py"],
    ["python", "src/plot_skills.py"],
]

for cmd in steps:
    print("\nRunning:", " ".join(cmd))
    r = subprocess.run(cmd)
    if r.returncode != 0:
        sys.exit(r.returncode)

print("\nDONE. Check data/ and report/ folders.")
