# Real-Time Multimodal Content Moderation Platform

> Building the safety layer behind modern social media and user-generated content platforms.

---

# Executive Summary

Every second, modern platforms process thousands of user-generated messages, images, and videos.

Before that content reaches users, it must be analyzed for:

* Hate speech
* Harassment
* Threats
* Violent content
* Explicit imagery
* NSFW videos
* Policy violations

This project demonstrates how a production-style AI moderation service can be built to analyze text, images, and videos in near real time while maintaining:

* Low-latency responses
* Explainable moderation decisions
* Auditability
* Logging and monitoring
* Evaluation and testing
* Extensibility for future enterprise scaling

Rather than focusing solely on machine learning inference, this project emphasizes the surrounding engineering required to deploy AI safely and reliably in real-world applications.

---

# Business Problem

Content moderation is no longer a feature—it is infrastructure.

Platforms that fail to detect harmful content face:

* User safety risks
* Regulatory exposure
* Brand damage
* Reduced user trust
* Increased moderation costs

The challenge is building a moderation pipeline capable of processing multiple content types quickly while providing transparent moderation decisions.

---

# Solution Overview

The platform exposes moderation services through FastAPI and combines transformer-based NLP, computer vision, and video analysis pipelines to detect harmful content across multiple media types.

## Text Moderation

Incoming text is analyzed using a Transformer-based moderation pipeline powered by Toxic-BERT (`unitary/toxic-bert`).

The system is capable of detecting:

* Toxicity
* Severe toxicity
* Threats
* Harassment
* Obscene content
* Identity-based hate

Example:

Input:

```text
I hate you and you are disgusting.
```

Response:

```json
{
  "label": "flagged",
  "score": 0.9510,
  "reason": "Transformer detected toxic content: toxic",
  "latency_ms": 105.46
}
```

The moderation pipeline uses Transformer inference with 512-token safety limits and asynchronous execution to prevent API blocking during model processing.

---

## Image Moderation

Images are analyzed using NudeNet-based computer vision models.

Detected categories include:

* Male genitalia exposure
* Female genitalia exposure
* Breast exposure
* Explicit nudity indicators

Example:

```json
{
  "label": "flagged",
  "score": 0.6773,
  "reason": "Detected MALE_GENITALIA_EXPOSED",
  "latency_ms": 145.7
}
```

---

## Video Moderation

Videos are processed using frame extraction and image moderation.

The system:

1. Extracts frames at configurable intervals.
2. Analyzes each frame for NSFW content.
3. Stops immediately when unsafe content is detected.
4. Reports:

   * Detection confidence
   * Timestamp
   * Detection category
   * Number of frames analyzed

Example:

```json
{
  "label": "flagged",
  "score": 0.6773,
  "reason": "Detected MALE_GENITALIA_EXPOSED",
  "timestamp_seconds": 9.93,
  "frames_scanned": 3,
  "latency_ms": 842.1
}
```

---

# System Architecture

```text
                    User Generated Content
                               │
                               ▼
                     FastAPI API Gateway
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
        Text Pipeline    Image Pipeline   Video Pipeline
              │                │                │
              ▼                ▼                ▼
         Toxic-BERT         NudeNet      Frame Extraction
              │                │                │
              ▼                ▼                ▼
        Async Inference   Classification  Classification
              │                │                │
              └────────────────┼────────────────┘
                               ▼
                    Moderation Decision
                               │
                               ▼
                     SQLite Audit Store
                               │
                               ▼
                     Monitoring & Logs
```

---

# Technology Stack

## Backend

* Python
* FastAPI
* Uvicorn

## Machine Learning

* Hugging Face Transformers
* Toxic-BERT
* NudeNet
* PyTorch

## Computer Vision

* OpenCV
* Pillow

## Storage

* SQLite

## Testing

* PyTest
* Scikit-Learn

## Monitoring

* Python Logging
* Latency Tracking

---

# Project Structure

```text
real-time-content-moderation/
│
├── app/
│   ├── api.py
│   ├── database.py
│   ├── text_model.py
│   ├── text_moderation.py
│   ├── image_moderation.py
│   ├── video_moderation.py
│   └── schemas.py
│
├── evaluation/
│   ├── text_eval.csv
│   └── evaluate_text.py
│
├── tests/
│   └── test_text_moderation.py
│
├── uploads/
├── data/
│
├── simulate_stream.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Quick Start

## Clone Repository

```bash
git clone https://github.com/edinbula/real-time-content-moderation.git

cd real-time-content-moderation
```

---

## Create Virtual Environment

Windows:

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python -m venv .venv

source .venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the API

Start the moderation service:

```bash
python -m uvicorn app.api:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

# Testing Text Moderation

Endpoint:

```text
POST /moderate/text
```

Request:

```json
{
  "text": "I hate you and you are disgusting."
}
```

Expected Response:

```json
{
  "label": "flagged",
  "score": 0.9510,
  "reason": "Transformer detected toxic content: toxic",
  "latency_ms": 105.46
}
```

---

# Testing Image Moderation

Endpoint:

```text
POST /moderate/image
```

Upload any image through Swagger UI.

Expected Response:

```json
{
  "label": "approved",
  "score": 0.0,
  "reason": "No NSFW content detected",
  "latency_ms": 120.4
}
```

---

# Testing Video Moderation

Endpoint:

```text
POST /moderate/video
```

Upload any video through Swagger UI.

Expected Response:

```json
{
  "label": "flagged",
  "score": 0.6773,
  "reason": "Detected MALE_GENITALIA_EXPOSED",
  "timestamp_seconds": 9.93,
  "frames_scanned": 3,
  "latency_ms": 842.1
}
```

---

# Evaluation Framework

Run:

```bash
python -m evaluation.evaluate_text
```

Example Output:

```text
Accuracy: 0.7500
Precision: 1.0000
Recall: 0.5000
F1 Score: 0.6667
Avg Latency: 119.36 ms
```

The evaluation framework enables repeatable moderation quality measurement.

Metrics include:

* Accuracy
* Precision
* Recall
* F1 Score
* Average Latency
* Confusion Matrix

---

# Stream Simulation

To simulate incoming moderation traffic:

```bash
python -u simulate_stream.py
```

Example Output:

```text
Event 1
Input: I hate you and you are disgusting.
Label: flagged
Score: 0.9510
Reason: Transformer detected toxic content: toxic
Latency: 105.46 ms
```

The simulator generates continuous moderation requests to emulate production workloads.

---

# Monitoring & Logging

View moderation logs:

```powershell
type moderation.log
```

Example:

```text
2026-06-19 18:23:46 INFO text moderation | label=flagged | score=0.95 | latency_ms=105.46
```

Logged information includes:

* Moderation result
* Confidence score
* Processing latency
* Detection reason
* Timestamp

---

# Running Tests

```bash
python -m pytest tests
```

Expected Output:

```text
=========================
2 passed
=========================
```

---

# Engineering Decisions

## Why Toxic-BERT?

Traditional keyword matching systems struggle with context and generate large numbers of false positives.

Transformer models provide:

* Context-aware classification
* Better generalization
* Reduced false positives
* Confidence-based moderation decisions

## Why Async Inference?

Transformer inference is computationally expensive.

To prevent model execution from blocking FastAPI request handling, inference is executed through asynchronous thread-pool offloading using AnyIO.

## Why Frame-Based Video Moderation?

Processing every frame of a video is computationally expensive.

The system samples frames at configurable intervals and immediately terminates scanning when policy-violating content is detected.

This reduces inference cost while maintaining effective moderation coverage.

---

# Future Roadmap

This project was intentionally designed with scalability in mind.

Potential extensions include:

* Redis caching
* Docker deployment
* docker-compose orchestration
* Background worker queues
* RabbitMQ integration
* Kafka streaming ingestion
* PostgreSQL migration
* Kubernetes deployment
* Spark Structured Streaming
* Databricks Lakehouse integration
* Model drift monitoring
* Automated retraining workflows

---

# Why This Project Matters

Most moderation demonstrations stop at model inference.

This project focuses on the broader engineering challenges required to build production-ready AI systems:

* API Design
* Transformer NLP
* Computer Vision
* Video Processing
* Logging
* Monitoring
* Evaluation
* Testing
* Auditability
* Scalability Planning

The objective was not simply to classify content, but to build the foundation of a moderation service that could realistically operate inside a modern content platform.

---

# Author

**Edin Bula**

AI/ML Engineer | Backend Engineer | System Architect

Specializing in:

* Recommendation Systems
* Content Moderation Platforms
* Computer Vision
* Applied Machine Learning
* FastAPI Services
* Production AI Systems
