import os
import cv2
import tempfile

from app.image_moderation import moderate_image


def moderate_video(video_path, scan_interval_seconds=5):
    video = cv2.VideoCapture(video_path)

    if not video.isOpened():
        return {
            "label": "flagged",
            "score": 1.0,
            "reason": "Could not open video file"
        }

    fps = video.get(cv2.CAP_PROP_FPS)

    if fps <= 0:
        fps = 25

    frame_interval = int(fps * scan_interval_seconds)

    frame_count = 0
    scanned_frames = 0

    while True:
        success, frame = video.read()

        if not success:
            break

        if frame_count % frame_interval == 0:
            timestamp_seconds = round(frame_count / fps, 2)

            with tempfile.NamedTemporaryFile(
                suffix=".jpg",
                delete=False
            ) as temp_file:
                temp_frame_path = temp_file.name

            cv2.imwrite(temp_frame_path, frame)

            result = moderate_image(temp_frame_path)

            os.remove(temp_frame_path)

            scanned_frames += 1

            if result["label"] == "flagged":
                video.release()

                return {
                    "label": "flagged",
                    "score": result["score"],
                    "reason": result["reason"],
                    "timestamp_seconds": timestamp_seconds,
                    "frames_scanned": scanned_frames
                }

        frame_count += 1

    video.release()

    return {
        "label": "approved",
        "score": 0.0,
        "reason": "No NSFW content detected in sampled video frames",
        "frames_scanned": scanned_frames
    }