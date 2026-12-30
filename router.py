"""Bilingual rules for a fictional subscription service."""
import json
import re
import sys
from pathlib import Path

RULES = {
    "billing": ("invoice", "billing", "receipt", "فاکتور", "رسید"),
    "access": ("login", "sign in", "password", "ورود", "رمز"),
    "plans": ("pricing", "plan", "upgrade", "پلن", "قیمت"),
}
ESCALATE = ("refund", "fraud", "human", "agent", "بازگشت وجه", "اپراتور", "تقلب")


def normalize(text):
    text = text.casefold().translate(str.maketrans("يك", "یک"))
    return " " + " ".join(re.findall(r"\w+", text)) + " "


def classify(message):
    text = normalize(message)
    def matches(words):
        return any(normalize(word) in text for word in words)
    if matches(ESCALATE):
        return "human_review"
    hits = [name for name, words in RULES.items() if matches(words)]
    return hits[0] if len(hits) == 1 else "clarify"


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(classify(" ".join(sys.argv[1:])))
    else:
        cases = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf8"))
        errors = [(msg, want, classify(msg)) for msg, want in cases if classify(msg) != want]
        print(f"{len(cases)-len(errors)}/{len(cases)} fixtures matched")
        for error in errors:
            print(error)
        sys.exit(bool(errors))
