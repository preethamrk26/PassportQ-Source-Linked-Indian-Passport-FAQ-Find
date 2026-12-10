# Quick start

## 1. Open the project

Extract the ZIP, open the `passport-qa` folder in VS Code, then choose **Terminal → New Terminal**.

## 2. Install the packages

```bash
python -m pip install -r requirements.txt
```

## 3. Train the latest model

```bash
python train.py
```

It should print: `Saved retrieval model using 65 Q&A entries.`

## 4. Run the demo

```bash
python app.py
```

Try: `How can I tell if a passport website is fake or a scam?`

Type `q` to quit. The demo is informational; use its official Passport Seva links to verify answers.

## Before public upload

Review the dataset and its links. Push the code and documentation to GitHub. Upload `data/passport_qa.csv` and `DATA_CARD.md` to Kaggle. The hackathon prompt also asks for a Hugging Face link; upload the newly trained `model/passport_qa.joblib` with `MODEL_CARD.md` to a Hugging Face model repository. Add the resulting links to `SUBMISSION_DRAFT.md` and the hackathon form.
