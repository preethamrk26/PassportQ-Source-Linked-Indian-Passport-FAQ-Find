# PassportQ Dataset Card

## Dataset

Small 65-row English FAQ-style dataset for a student prototype about Indian passport services. Each row has a question, a concise answer, a topic, an official Passport Seva source URL, a review date, and a coverage label.

## How it was made

Examples were manually drafted as common questions and paraphrased answers based on the linked official pages. Examples labeled `refer` intentionally direct users to official guidance when the case is outside the project's scope or information can change. They are not real applicant conversations and contain no personal data.

## Intended use

Learning, hackathon demonstration, and research on source-linked FAQ retrieval. Not for making passport application decisions.

## Limitations

Only English; small dataset; not comprehensive; may not cover regional or unusual cases. Similarity matching can return an inappropriate answer. Official pages are the authority and may be updated after the listed review date.

## Privacy

No personal data is intentionally included. Do not add real passport applications, identity numbers, addresses, phone numbers, payment information, passwords, or OTPs.

## Maintenance

Recheck links and answers against the official pages before each public release. Update `reviewed_on` only after actually reviewing a row's source.

## License

The project proposes CC BY 4.0 for the original question/answer compilation. Linked government websites remain their own sources; users should check source terms before reusing source material.
