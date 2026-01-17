import csv
import requests
import re
from datetime import datetime

API_URL = "https://remoteok.com/api"

def main():
    query = input("Enter the job role you want to search for: ").strip().lower()

    if not query:
        print("No job role entered. Exiting.")
        return

    response = requests.get(API_URL, headers={"User-Agent": "Mozilla/5.0"})
    response.raise_for_status()

    data = response.json()
    jobs = data[1:]

    query_words = re.findall(r"[a-z0-9]+", query)

    filtered = []
    for job in jobs:
        text = (
            job.get("position", "") + " " +
            job.get("description", "") + " " +
            " ".join(job.get("tags", []))
        ).lower()

        text_words = set(re.findall(r"[a-z0-9]+", text))

        if all(w in text_words for w in query_words):
            filtered.append(job)

    print(f"Found jobs for '{query}': {len(filtered)}")

    out_file = f"data/jobs_{query.replace(' ', '_')}.csv"

    with open(out_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "portal",
                "job_title",
                "company",
                "location",
                "job_url",
                "date_scraped",
                "description_text"
            ]
        )
        writer.writeheader()

        for job in filtered:
            writer.writerow({
                "portal": "RemoteOK",
                "job_title": job.get("position", ""),
                "company": job.get("company", ""),
                "location": job.get("location", "Remote"),
                "job_url": job.get("url", ""),
                "date_scraped": datetime.now().isoformat(timespec="seconds"),
                "description_text": job.get("description", "")
            })

    # ✅ THIS MUST BE INSIDE main()
    print("Saved:", out_file)


if __name__ == "__main__":
    main()
