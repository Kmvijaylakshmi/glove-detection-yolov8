# Gloved vs Ungloved Hand Detection

## Dataset
Hand Glove Detection dataset from Roboflow Universe  
https://universe.roboflow.com/

## Model
YOLOv8 (Ultralytics)

## Preprocessing & Training
- Used YOLOv8 pretrained model
- Image size: 640x640
- Trained for 25 epochs
- Default YOLO augmentations

## What Worked
- Good detection on clear images
- Fast inference suitable for real-time use

## What Didn’t Work
- Partial or blurry hands sometimes missed
- Small hands reduce confidence

## How to Run
python detection_script.py --input test_images --output output --logs logs
