import time
import pandas as pd
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

from app.text_moderation import moderate_text


DATA_PATH = "evaluation/text_eval.csv"


def evaluate():
    df = pd.read_csv(DATA_PATH)

    true_labels = []
    predicted_labels = []
    latencies = []

    for _, row in df.iterrows():
        text = row["text"]
        true_label = row["label"]

        start_time = time.time()
        result = moderate_text(text)
        latency_ms = (time.time() - start_time) * 1000

        predicted_label = result["label"]

        true_labels.append(true_label)
        predicted_labels.append(predicted_label)
        latencies.append(latency_ms)

    accuracy = accuracy_score(true_labels, predicted_labels)
    precision = precision_score(true_labels, predicted_labels, pos_label="flagged")
    recall = recall_score(true_labels, predicted_labels, pos_label="flagged")
    f1 = f1_score(true_labels, predicted_labels, pos_label="flagged")

    print("Text Moderation Evaluation")
    print("--------------------------")
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1 Score:  {f1:.4f}")
    print(f"Avg Latency: {sum(latencies) / len(latencies):.2f} ms")

    print("\nConfusion Matrix:")
    print(confusion_matrix(true_labels, predicted_labels, labels=["approved", "flagged"]))


if __name__ == "__main__":
    evaluate()