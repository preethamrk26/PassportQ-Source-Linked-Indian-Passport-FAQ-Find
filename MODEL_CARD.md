---
language:
- en
license: mit
tags:
- information-retrieval
- question-answering
- india
- passport
---

# PassportQ English FAQ Retriever

## Summary

PassportQ is a small student hackathon prototype that retrieves a close question from a curated English FAQ about Indian passport services and returns its reviewed short answer plus an official Passport Seva source URL. This is information retrieval, not a generative answer model.

## Intended use

Educational demos and exploration of source-linked FAQ retrieval. Users should open the cited official source and confirm current information.

## Out of scope

It is not an official government tool and must not make application decisions. It does not determine eligibility or provide definitive advice for minors, Tatkaal, reissue, overseas applications, or unusual cases. Questions about fees, processing time, or changing procedures should be verified on the live official portal.

## Training

`train.py` builds a TF-IDF question index from `data/passport_qa.csv` using unigrams and bigrams. At inference, the closest dataset question is selected by cosine similarity; its answer and source are returned. The score is a similarity score, not calibrated confidence.

## Data

The CSV contains 65 English question-answer examples, topic labels, source URLs, review dates, and `covered`/`refer` coverage labels. Answers are short paraphrased summaries; the official links are the authority. The dataset is small and not representative of every Indian applicant, language, region, or service type. Review each entry before release.

## Risks and limitations

The nearest question can be a poor match, especially for unseen wording or special cases. The system can surface stale or incomplete summaries. It does not collect personal information; users should not enter passport numbers, addresses, passwords, or OTPs. Always use the official Passport Seva website for applications and decisions.

## Evaluation

No independent benchmark has been run yet. Do not report an accuracy number until a held-out set of independently written questions has been labeled and evaluated without near-duplicate leakage.

## Sources

See `README.md` for official Passport Seva source pages. Sources checked on 2026-12-02; they may change.

## Creator

Student hackathon project. Not affiliated with the Government of India.
