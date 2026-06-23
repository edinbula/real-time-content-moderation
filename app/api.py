import os
import shutil
import time
import logging
import anyio
from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel

from app.database import init_db, save_log, get_logs
from app.text_moderation import moderate_text
from app.image_moderation import moderate_image
from app.video_moderation import moderate_video


UPLOAD_DIR = "uploads"
logging.basicConfig(
    filename="moderation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)
app = FastAPI(
    title="Real-Time Content Moderation API",
    description="A multimodal moderation pipeline for text, image, and video content",
    version="1.0.0"
)


class TextRequest(BaseModel):
    text: str


@app.on_event("startup")
def startup():
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    os.makedirs("data", exist_ok=True)
    init_db()


@app.get("/")
def home():
    return {
        "message": "Content Moderation API is running"
    }


@app.post("/moderate/text")
async def moderate_text_endpoint(request: TextRequest):
    start_time = time.time()

    result = await anyio.to_thread.run_sync(
    moderate_text,
    request.text
)

    latency_ms = round((time.time() - start_time) * 1000, 2)

    save_log(
        content_type="text",
        input_text=request.text,
        file_path=None,
        label=result["label"],
        score=result["score"],
        reason=result["reason"]
    )

    logger.info(
        f"text moderation | label={result['label']} | score={result['score']} | latency_ms={latency_ms}"
    )

    result["latency_ms"] = latency_ms

    return result


@app.post("/moderate/image")
def moderate_image_endpoint(file: UploadFile = File(...)):
    start_time = time.time()

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = moderate_image(file_path)

    latency_ms = round((time.time() - start_time) * 1000, 2)

    save_log(
        content_type="image",
        input_text=None,
        file_path=file_path,
        label=result["label"],
        score=result["score"],
        reason=result["reason"]
    )

    logger.info(
        f"image moderation | file={file.filename} | label={result['label']} | score={result['score']} | latency_ms={latency_ms}"
    )

    result["latency_ms"] = latency_ms

    return result


@app.post("/moderate/video")
def moderate_video_endpoint(file: UploadFile = File(...)):
    start_time = time.time()

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = moderate_video(
        file_path,
        scan_interval_seconds=5
    )

    latency_ms = round((time.time() - start_time) * 1000, 2)

    save_log(
        content_type="video",
        input_text=None,
        file_path=file_path,
        label=result["label"],
        score=result["score"],
        reason=result["reason"]
    )

    logger.info(
        f"video moderation | file={file.filename} | label={result['label']} | score={result['score']} | latency_ms={latency_ms}"
    )

    result["latency_ms"] = latency_ms

    return result

@app.get("/logs")
def logs():
    rows = get_logs()

    return {
        "logs": [
            {
                "id": row[0],
                "content_type": row[1],
                "label": row[2],
                "score": row[3],
                "reason": row[4],
                "created_at": row[5]
            }
            for row in rows
        ]
    }