BANNED_WORDS = [
    "hate",
    "kill",
    "violence",
    "weapon",
    "abuse",
    "threat"
]


def moderate_text(text):
    lower_text = text.lower()

    matched_words = [
        word for word in BANNED_WORDS
        if word in lower_text
    ]

    if matched_words:
        return {
            "label": "flagged",
            "score": 0.95,
            "reason": f"Matched risky words: {', '.join(matched_words)}"
        }

    return {
        "label": "approved",
        "score": 0.05,
        "reason": "No risky text patterns detected"
    }