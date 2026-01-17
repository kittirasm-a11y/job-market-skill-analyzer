# Job Market Skill Analyzer

This project is a Python-based tool that scrapes job listings from the RemoteOK public API
and analyzes the most frequently requested skills for data-related roles.

## Features
- Scrapes real job market data (RemoteOK)
- Cleans and preprocesses job descriptions
- Extracts and ranks required skills
- Generates visualizations (bar charts)
- Interactive CLI tool for role-based queries

## Technologies
- Python
- Requests
- Pandas
- Matplotlib

## How to Run

```bash
pip install -r requirements.txt
python src/scrape_remoteok.py
python src/clean.py
python src/skills.py
python src/plot_skills.py
