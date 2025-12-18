import os
import json
import cv2
import argparse
from ultralytics import YOLO

def run_detection(input_dir, output_dir, log_dir, conf):
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(log_dir, exist_ok=True)

    model = YOLO("best.pt")

    for img_name in os.listdir(input_dir):
        if not img_name.endswith(".jpg"):
            continue

        img_path = os.path.join(input_dir, img_name)
        results = model(img_path, conf=conf)

        detections = []

        for r in results:
            for box in r.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                label = model.names[int(box.cls)]
                confidence = float(box.conf)

                detections.append({
                    "label": label,
                    "confidence": round(confidence, 2),
                    "bbox": [x1, y1, x2, y2]
                })

        # Save JSON
        log_path = os.path.join(log_dir, img_name.replace(".jpg", ".json"))
        with open(log_path, "w") as f:
            json.dump({
                "filename": img_name,
                "detections": detections
            }, f, indent=2)

        # Save annotated image
        annotated = results[0].plot()
        cv2.imwrite(os.path.join(output_dir, img_name), annotated)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", default="output")
    parser.add_argument("--logs", default="logs")
    parser.add_argument("--confidence", type=float, default=0.4)

    args = parser.parse_args()
    run_detection(args.input, args.output, args.logs, args.confidence)
