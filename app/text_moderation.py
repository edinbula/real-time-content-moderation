from transformers import pipeline


MODEL_NAME = "unitary/toxic-bert"

classifier = pipeline(
    "text-classification",
    model=MODEL_NAME,
    top_k=None
)


TOXIC_LABELS = {
    "toxic",
    "severe_toxic",
    "obscene",
    "threat",
    "insult",
    "identity_hate"
}


def moderate_text(text):
    if not text or not text.strip():
        return {
            "label": "approved",
            "score": 0.0,
            "reason": "Empty or blank text"
        }

    results = classifier(
        text,
        truncation=True,
        max_length=512
    )[0]

    highest_score = 0.0
    matched_label = None

    for result in results:
        label = result["label"].lower()
        score = result["score"]

        if label in TOXIC_LABELS and score > highest_score:
            highest_score = score
            matched_label = label

    if highest_score >= 0.30:
        return {
            "label": "flagged",
            "score": round(highest_score, 4),
            "reason": f"Transformer detected toxic content: {matched_label}"
        }

    return {
        "label": "approved",
        "score": round(highest_score, 4),
        "reason": "Text passed transformer-based moderation"
    }