from pathlib import Path
from utils.csv_tools import read_csv

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "emails.csv"

def main():
    rows = read_csv(DATA_PATH)
    print(f"Loaded {len(rows)} email messages.")
    spam_count = sum(1 for r in rows if r["label"].lower() == "spam")
    print(f"Spam Messages: {spam_count} ({spam_count/len(rows)*100:.1f}%)")
    print(f"Ham Messages : {len(rows)-spam_count}")

if __name__ == '__main__':
    main()
