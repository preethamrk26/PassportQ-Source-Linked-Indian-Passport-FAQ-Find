"""Train a small TF-IDF retrieval model from the reviewed Q&A CSV."""
from pathlib import Path
import csv
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer

ROOT = Path(__file__).parent
DATA = ROOT / "data" / "passport_qa.csv"
MODEL_DIR = ROOT / "model"

with DATA.open(encoding="utf-8", newline="") as f:
    # The starter file was hand-written and some answer cells contain commas.
    # Reassemble those cells and rewrite a standards-compliant CSV for release.
    raw = list(csv.reader(f))

rows = []
for line_number, fields in enumerate(raw[1:], start=2):
    if len(fields) < 7:
        raise ValueError(f"Malformed dataset row {line_number}: expected at least 7 fields")
    row = {
        "id": fields[0], "question": fields[1], "answer": ",".join(fields[2:-4]),
        "topic": fields[-4], "source_url": fields[-3], "reviewed_on": fields[-2],
        "coverage": fields[-1],
    }
    if row["coverage"] not in {"covered", "refer"}:
        raise ValueError(f"Unexpected coverage value in row {line_number}: {row['coverage']}")
    rows.append(row)

with DATA.open("w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "question", "answer", "topic", "source_url", "reviewed_on", "coverage"])
    writer.writeheader()
    writer.writerows(rows)

# Each row is a curated question/answer pair. The model indexes questions;
# the app returns the reviewed answer and its official source.
vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", strip_accents="unicode")
matrix = vectorizer.fit_transform([r["question"] for r in rows])
MODEL_DIR.mkdir(exist_ok=True)
joblib.dump({"vectorizer": vectorizer, "matrix": matrix, "rows": rows}, MODEL_DIR / "passport_qa.joblib")
print(f"Saved retrieval model using {len(rows)} Q&A entries.")
