from pathlib import Path
import re
import sys
sys.path.append(str(Path(__file__).resolve().parents[1]))
from utils.csv_tools import read_csv, write_csv

BASE = Path(__file__).resolve().parents[2]

def clean_data():
    raw = read_csv(BASE / "data" / "raw" / "emails.csv")
    cleaned = []
    for r in raw:
        sub = re.sub(r'[^a-zA-Z0-9 ]', ' ', r["subject"]).strip().lower()
        body = re.sub(r'[^a-zA-Z0-9 ]', ' ', r["body"]).strip().lower()
        lbl = r["label"].strip().title()

        cleaned.append({
            "email_id": r["email_id"].strip(),
            "subject_clean": sub,
            "body_clean": body,
            "label": lbl
        })
    write_csv(BASE / "data" / "processed" / "emails_clean.csv", cleaned)
    print(f"Wrote {len(cleaned)} cleaned records to data/processed/emails_clean.csv")

if __name__ == "__main__":
    clean_data()
