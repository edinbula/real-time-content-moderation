from nudenet import NudeDetector

detector = NudeDetector()

NSFW_THRESHOLDS = {
    "ANUS_EXPOSED": 0.50,
    "FEMALE_GENITALIA_EXPOSED": 0.50,
    "MALE_GENITALIA_EXPOSED": 0.50,
    "FEMALE_BREAST_EXPOSED": 0.60,
    "BUTTOCKS_EXPOSED": 0.70
}


def moderate_image(file_path):
    try:
        detections = detector.detect(file_path)

        highest_score = 0.0
        matched_class = None

        for detection in detections:
            class_name = detection["class"]
            score = detection["score"]

            if class_name in NSFW_THRESHOLDS:
                threshold = NSFW_THRESHOLDS[class_name]

                if score >= threshold and score > highest_score:
                    highest_score = score
                    matched_class = class_name

        if matched_class:
            return {
                "label": "flagged",
                "score": round(highest_score, 4),
                "reason": f"Detected {matched_class}"
            }

        return {
            "label": "approved",
            "score": 0.0,
            "reason": "No NSFW content above threshold detected"
        }

    except Exception as e:
        return {
            "label": "flagged",
            "score": 1.0,
            "reason": str(e)
        }