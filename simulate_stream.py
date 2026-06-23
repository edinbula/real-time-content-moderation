import time
import requests


API_URL = "http://127.0.0.1:8000/moderate/text"

sample_messages = [
    "This is a normal comment about technology.",
    "I really like this platform.",
    "This contains violence.",
    "Thank you for your help.",
    "You are abusive and hateful.",
    "This article is useful and informative.",
    "This is a threat.",
]


def simulate_stream(delay_seconds=1):
    print("Starting simulated moderation stream...\n")

    for index, message in enumerate(sample_messages, start=1):
        payload = {
            "text": message
        }

        try:
            response = requests.post(
                API_URL,
                json=payload,
                timeout=10
            )

            result = response.json()

            print(f"Event {index}")
            print(f"Input: {message}")
            print(f"Label: {result.get('label')}")
            print(f"Score: {result.get('score')}")
            print(f"Reason: {result.get('reason')}")
            print(f"Latency: {result.get('latency_ms')} ms")
            print("-" * 50)

        except Exception as error:
            print(f"Failed to process event {index}: {error}")

        time.sleep(delay_seconds)


if __name__ == "__main__":
    simulate_stream()