"""Command-line entry point for the push-up counter app."""

from __future__ import annotations

import argparse

import cv2
import mediapipe as mp
import numpy as np

from .geometry import calculate_angle


WINDOW_NAME = "Push-up Counter"
ACCENT_COLOR = (255, 105, 180)
UP_ANGLE_THRESHOLD = 160
DOWN_ANGLE_THRESHOLD = 90


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Track push-ups from a webcam feed using MediaPipe pose detection."
    )
    parser.add_argument(
        "--camera-index",
        type=int,
        default=0,
        help="Camera index passed to OpenCV. Default: 0",
    )
    parser.add_argument(
        "--min-detection-confidence",
        type=float,
        default=0.5,
        help="Minimum pose detection confidence. Default: 0.5",
    )
    parser.add_argument(
        "--min-tracking-confidence",
        type=float,
        default=0.5,
        help="Minimum pose tracking confidence. Default: 0.5",
    )
    return parser.parse_args()


def run_pushup_counter(
    camera_index: int,
    min_detection_confidence: float,
    min_tracking_confidence: float,
) -> int:
    """Run the real-time push-up counter application."""
    mp_pose = mp.solutions.pose
    mp_drawing = mp.solutions.drawing_utils
    counter = 0
    stage = None

    pose = mp_pose.Pose(
        min_detection_confidence=min_detection_confidence,
        min_tracking_confidence=min_tracking_confidence,
    )
    cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        pose.close()
        raise RuntimeError(
            f"Unable to access camera index {camera_index}. "
            "Check your webcam permissions or try a different index."
        )

    try:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                print("Camera frame could not be read. Stopping capture.")
                break

            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(rgb_frame)

            if results.pose_landmarks:
                landmarks = results.pose_landmarks.landmark
                shoulder = [
                    landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x,
                    landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y,
                ]
                elbow = [
                    landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].x,
                    landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].y,
                ]
                wrist = [
                    landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].x,
                    landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].y,
                ]

                angle = calculate_angle(shoulder, elbow, wrist)

                if angle > UP_ANGLE_THRESHOLD:
                    stage = "up"
                if angle < DOWN_ANGLE_THRESHOLD and stage == "up":
                    stage = "down"
                    counter += 1
                    print(f"Push-up count: {counter}")

                frame_height, frame_width = frame.shape[:2]
                elbow_coords = tuple(np.multiply(elbow, [frame_width, frame_height]).astype(int))
                cv2.putText(
                    frame,
                    f"{angle:.1f}",
                    elbow_coords,
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.2,
                    ACCENT_COLOR,
                    3,
                    cv2.LINE_AA,
                )

                mp_drawing.draw_landmarks(frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS)

            cv2.putText(
                frame,
                f"Push-ups: {counter}",
                (10, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.2,
                ACCENT_COLOR,
                3,
                cv2.LINE_AA,
            )

            cv2.imshow(WINDOW_NAME, frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
        pose.close()

    return counter


def main() -> int:
    """CLI entry point."""
    args = parse_args()
    try:
        run_pushup_counter(
            camera_index=args.camera_index,
            min_detection_confidence=args.min_detection_confidence,
            min_tracking_confidence=args.min_tracking_confidence,
        )
    except RuntimeError as exc:
        print(exc)
        return 1
    return 0
