# PassportQ: Source-Linked Indian Passport FAQ Dataset

PassportQ is a small English FAQ dataset for a student hackathon project. It pairs common questions about Indian passport services with concise, source-linked answers, topic labels, review dates, and a coverage label that marks when users should be referred to official guidance.

The dataset is designed for a simple TF-IDF retrieval baseline. It is not an official government resource, and it does not replace the live Passport Seva portal. Please verify all requirements using the official source links. Special cases and changing information should be referred to Passport Seva.

The examples are manually drafted paraphrases, not real user conversations. No personal data is included. Sources and limitations are described in `DATA_CARD.md`.

## Columns

- `id`: row identifier
- `question`: English question
- `answer`: concise informational response or referral
- `topic`: broad subject label
- `source_url`: official Passport Seva page to verify
- `reviewed_on`: date the linked page was checked
- `coverage`: `covered` or `refer`

## Important

Small prototype dataset; answers may be incomplete or stale. Never enter private application information into the demo. For current requirements, fees, appointments, and decisions, use https://www.passportindia.gov.in/psp/.
