"""Command-line demo for PassportQ."""
from pathlib import Path
import csv
import joblib

ROOT = Path(__file__).parent
MODEL = ROOT / "model" / "passport_qa.joblib"

if not MODEL.exists():
    raise SystemExit("Model not found. First run: python train.py")

bundle = joblib.load(MODEL)
vectorizer, matrix, rows = bundle["vectorizer"], bundle["matrix"], bundle["rows"]
with (ROOT / "data" / "passport_qa.csv").open(encoding="utf-8", newline="") as f:
    current_row_count = sum(1 for _ in csv.DictReader(f))
if len(rows) != current_row_count:
    raise SystemExit("Dataset changed since the model was trained. Run 'python train.py' first, then try again.")
print("PassportQ — ask a general question about applying for an Indian passport.")
print("This demo is informational. Verify requirements on the official Passport Seva site.")

while True:
    question = input("\nQuestion (or 'q' to quit): ").strip()
    if question.lower() in {"q", "quit", "exit"}:
        break
    if not question:
        continue

    # Route website-authenticity questions only to the reviewed safety entries.
    safety_words = {"fake", "scam", "fraud", "fraudulent", "unofficial", "genuine", "legit", "phishing"}
    words = set(question.lower().replace("?", " ").replace("!", " ").split())
    if words & safety_words:
        candidates = [i for i, item in enumerate(rows) if item["topic"] == "safety"]
        candidate_matrix = matrix[candidates]
        safety_scores = (vectorizer.transform([question]) @ candidate_matrix.T).toarray()[0]
        best = candidates[int(safety_scores.argmax())]
        row = rows[best]
        print(f"\n{row['answer']}")
        print("Topic: safety | Please use the official source below.")
        print(f"Official source: {row['source_url']}")
        continue

    scores = (vectorizer.transform([question]) @ matrix.T).toarray()[0]
    best = int(scores.argmax())
    row = rows[best]
    top_two = sorted(scores, reverse=True)[:2]
    if scores[best] < 0.16 or (len(top_two) > 1 and top_two[0] - top_two[1] < 0.015):
        print("I couldn't find a close reviewed answer. Please check Passport Seva directly:")
        print("https://www.passportindia.gov.in/psp/")
        continue
    print(f"\n{row['answer']}")
    if row["coverage"] == "refer":
        print("This question needs case-specific or current guidance. Please use the official source below.")
    print(f"Topic: {row['topic']} | Coverage: {row['coverage']} | Similarity: {scores[best]:.2f}")
    print(f"Official source: {row['source_url']}")
