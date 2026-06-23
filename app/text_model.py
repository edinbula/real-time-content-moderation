from transformers import pipeline


MODEL_NAME = "unitary/toxic-bert"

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

    def predict(self, text):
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

        toxic_score = 0.0
        toxic_label = None

        for result in results:
            label = result["label"].lower()
            score = result["score"]

            if label in TOXIC_LABELS and score > toxic_score:
                toxic_score = score
                toxic_label = label

        if toxic_score >= 0.30:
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


text_model = TextModerationModel()