# Real-Time Multimodal Content Moderation Pipeline

## Overview

A production-style AI moderation platform that analyzes text, images, and videos for potentially unsafe content using modern machine learning models.

The system exposes REST APIs through FastAPI and performs automated moderation using transformer-based NLP models and computer vision models. All moderation decisions are logged for auditing and review.

This project demonstrates backend engineering, machine learning inference, computer vision, video processing, API development, and content safety workflows commonly used in social media platforms.

---

## Features

### Text Moderation

* Transformer-based content analysis using RoBERTa
* Detection of hate speech and toxic content
* Confidence scoring
* Structured moderation decisions

### Image Moderation

* NudeNet integration
* Detection of exposed genitalia and other NSFW content
* Per-class confidence thresholds
* Explainable moderation results

### Video Moderation

* Video upload support
* Automatic frame extraction every 5 seconds
* NudeNet analysis on sampled frames
* Early stopping when unsafe content is detected
* Timestamp reporting of detected violations

### Moderation Logging

* SQLite audit trail
* Stores moderation decisions
* Confidence scores
* Detection reasons
* Processing timestamps

### API Layer

* FastAPI REST endpoints
* Interactive Swagger documentation
* Structured JSON responses
* File upload support

---

## Architecture

```text
User Content
      │
      ▼
 FastAPI API Layer
      │
      ├───────────────┐
      │               │
      ▼               ▼
 Text Pipeline    Media Pipeline
      │               │
      ▼               ▼
   RoBERTa        NudeNet
      │               │
      ▼               ▼
 Moderation Decision
      │
      ▼
 SQLite Audit Log
      │
      ▼
 API Response
```

---

## Technology Stack

### Backend

* Python 3.11
* FastAPI
* Uvicorn

### Machine Learning

* Transformers
* RoBERTa Hate Speech Model
* NudeNet

### Computer Vision

* OpenCV
* Pillow

### Storage

* SQLite

### Testing

* Pytest

---

## API Endpoints

### Moderate Text

```http
POST /moderate/text
```

Example Request:

```json
{
  "text": "This contains violence"
}
```

Example Response:

```json
{
  "label": "flagged",
  "score": 0.95,
  "reason": "Potentially unsafe content detected"
}
```

---

### Moderate Image

```http
POST /moderate/image
```

Example Response:

```json
{
  "label": "flagged",
  "score": 0.5855,
  "reason": "Detected MALE_GENITALIA_EXPOSED"
}
```

---

### Moderate Video

```http
POST /moderate/video
```

Example Response:

```json
{
  "label": "flagged",
  "score": 0.6773,
  "reason": "Detected MALE_GENITALIA_EXPOSED",
  "timestamp_seconds": 9.93,
  "frames_scanned": 3
}
```

---

### View Moderation Logs

```http
GET /logs
```

Returns all moderation events stored in SQLite.

---

## Running the Project

### Create Environment

```bash
python -m venv .venv
```

### Activate Environment

Windows:

```bash
.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Start API

```bash
python -m uvicorn app.api:app --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

---

## Testing

Run unit tests:

```bash
python -m pytest tests
```

Expected Result:

```text
2 passed
```

---

## Real-World Use Cases

* Social media moderation
* Community management platforms
* User-generated content filtering
* Trust and safety systems
* Marketplace content review
* Video sharing platforms

---

## Future Improvements

* Kafka event streaming
* RabbitMQ queue processing
* Human review dashboard
* Real-time WebSocket notifications
* Distributed moderation workers
* Docker deployment
* Kubernetes deployment
* PostgreSQL backend
* MLflow monitoring
* Multi-language moderation

---

## Key Skills Demonstrated

* Machine Learning
* Computer Vision
* Natural Language Processing
* Video Processing
* API Development
* FastAPI
* SQLite
* Content Moderation
* Testing
* Production-Oriented System Design

```

Built as a portfolio project demonstrating modern AI-powered content moderation workflows.
```
