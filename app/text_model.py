from transformers import pipeline


MODEL_NAME = "unitary/toxic-bert"
TOXIC_THRESHOLD = 0.30

TOXIC_LABELS = {
    "toxic",
    "severe_toxic",
    "obscene",
    "threat",
    "insult",
    "identity_hate"
}


class TextModerationModel:
    def __init__(self):
        self.classifier = pipeline(
            "text-classification",
            model=MODEL_NAME,
            top_k=None
        )

    def predict(self, text: str) -> dict:
        if not text or not text.strip():
            return {
                "label": "approved",
                "score": 0.0,
                "reason": "Empty or blank text"
            }

        results = self.classifier(
            text,
            truncation=True,
            max_length=512
        )[0]

        toxic_results = [
            result for result in results
            if result["label"].lower() in TOXIC_LABELS
        ]

        if toxic_results:
            highest = max(
                toxic_results,
                key=lambda item: item["score"]
            )

            toxic_score = highest["score"]
            toxic_label = highest["label"].lower()
        else:
            toxic_score = 0.0
            toxic_label = None

        if toxic_score >= TOXIC_THRESHOLD:
            return {
                "label": "flagged",
                "score": round(toxic_score, 4),
                "reason": f"Transformer detected toxic content: {toxic_label}"
            }

        return {
            "label": "approved",
            "score": round(toxic_score, 4),
            "reason": "Text passed transformer-based moderation"
        }