
from ultralytics import YOLO
import pandas as pd
import streamlit as st

@st.cache_resource
def load_model():
    return YOLO("yolo26n.pt")


def analyse_image(image):

    model = load_model()

    # Reduce large image dimensions
    image.thumbnail((800, 800))

    results = model.predict(
        source=image,
        imgsz=640,
        conf=0.30,
        device="cpu",
        verbose=False
    )

    detections = []

    result = results[0]

    for box in result.boxes:

        class_id = int(box.cls[0])
        confidence = float(box.conf[0])

        x1, y1, x2, y2 = box.xyxy[0].tolist()

        detections.append({
            "Object": model.names[class_id],
            "Confidence": round(confidence, 3),
            "X1": round(x1, 2),
            "Y1": round(y1, 2),
            "X2": round(x2, 2),
            "Y2": round(y2, 2)
        })

    annotated_image = result.plot()

    detection_df = pd.DataFrame(
        detections,
        columns=[
            "Object",
            "Confidence",
            "X1",
            "Y1",
            "X2",
            "Y2"
        ]
    )

    return annotated_image, detection_df
