import time
import csv
import requests
from bs4 import BeautifulSoup
from datetime import datetime
from urllib.parse import urljoin

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

BASE_URL = "https://remoteok.com"
SEARCH_URL = "https://remoteok.com/remote-data-analyst-jobs"

def get_soup(url):
    r = requests.get(url, headers=HEADERS, timeout=20)
    r.raise_for_status()
    return BeautifulSoup(r.text, "lxml")

def get_job_links():
    soup = get_soup(SEARCH_URL)
    links = []

    for row in soup.select("tr.job"):
        job_id = row.get("data-id")
        if job_id:
            links.append(urljoin(BASE_URL, f"/remote-jobs/{job_id}"))

    return list(set(links))

def scrape_job(job_url):
    soup = get_soup(job_url)

    title = soup.select_one("h1")
    company = soup.select_one(".company")
    location = soup.select_one(".location")
    desc = soup.select_one(".description")

    return {
        "portal": "RemoteOK",
        "job_title": title.get_text(strip=True) if title else "",
        "company": company.get_text(strip=True) if company else "",
        "location": location.get_text(strip=True) if location else "Remote",
        "job_url": job_url,
        "date_scraped": datetime.now().isoformat(timespec="seconds"),
        "description_text": desc.get_text(" ", strip=True) if desc else ""
    }

def main():
    links = get_job_links()
    print("Found jobs:", len(links))

    with open("data/jobs_remoteok.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "portal","job_title","company","location",
            "job_url","date_scraped","description_text"
        ])
        writer.writeheader()

        for i, link in enumerate(links[:20], start=1):
            try:
                job = scrape_job(link)
                writer.writerow(job)
                print(f"[{i}] OK:", job["job_title"])
                time.sleep(1)
            except Exception as e:
                print(f"[{i}] ERROR:", e)

if __name__ == "__main__":
    main()
