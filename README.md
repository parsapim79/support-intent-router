# Bilingual support intent router

A small English and Persian classifier for a fictional subscription business. It demonstrates a routing decision before a support agent retrieves product information.

## Try it with Python 3.10+
```sh
python router.py "Where is my invoice?"
python router.py "مشکل ورود"
python router.py "refund this invoice"
python router.py
```
Expected outputs are billing, access, human_review and 30/30 fixtures matched.

## Decision order
1. Normalize case, punctuation, spaces and two common Arabic/Persian letter variants.
2. Escalate requests containing a sensitive term or a request for a person.
3. Route a single topic to billing, access or plans. Ask for clarification when topics overlap or none matches.

Review [cases.json](cases.json) to see expected behavior. Add a pair and rerun the last command. The process exits with a nonzero code on a mismatch.

## Limitations
The 30 examples are synthetic regression checks. They cannot measure real user accuracy. Keyword matching misses paraphrases and can misinterpret negation. For instance, “I cannot log in” currently needs clarification. A useful next experiment is evaluating a model against a separately labeled set.

## Contribution
The owner supplied the underlying support problem and routing requirements. ChatGPT generated this standalone rules implementation and examples. The demo uses no external models, private prompts or company records and performs no account actions.
