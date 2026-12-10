# Hackathon submission draft

## Project name

PassportQ — Source-Linked Passport FAQ Retriever

## Idea description

PassportQ is an English question-answering prototype for common Indian passport application questions. It uses a curated, source-linked dataset of question-and-answer examples and a lightweight TF-IDF retrieval model to find a similar reviewed question, return its short answer, and show the official Passport Seva page to verify. When a question concerns a special case or changing information, the dataset labels it for referral to official guidance. This is an independent student project, not a government service.

## Links to add after publishing

- Kaggle dataset: TODO
- Hugging Face model: TODO
- Project repository: TODO
- Demo (optional): TODO

## What makes it useful

It demonstrates a transparent FAQ workflow: answers are paired with sources, and out-of-scope cases can be referred instead of treated as certain. The released dataset and retrieval baseline are small enough to inspect and reproduce.

## Known limits

English only, limited number of manually drafted examples, and basic similarity retrieval. It does not cover all applicant categories or provide official advice. The user should verify information using Passport Seva.
