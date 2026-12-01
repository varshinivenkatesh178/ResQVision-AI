
import pandas as pd

def analyse_damage(detections):

    if detections is None or detections.empty:
        return {
            "damage_level": "Unknown",
            "reason": "No objects detected for assessment.",
            "recommendation": "Upload a suitable disaster image."
        }

    detected_objects = detections["Object"].str.lower().tolist()

    people_count = detected_objects.count("person")
    vehicle_count = sum(
        1 for obj in detected_objects
        if obj in ["car", "truck", "bus", "motorcycle"]
    )

    # Prototype assessment based on detected objects.
    # This is NOT a trained structural damage detector.

    if people_count >= 3 or vehicle_count >= 3:
        level = "High Attention"
        reason = "Multiple people or vehicles detected."
        recommendation = (
            "Recommend human review and further field assessment."
        )

    elif people_count >= 1 or vehicle_count >= 1:
        level = "Moderate Attention"
        reason = "People or vehicles detected in the image."
        recommendation = (
            "Review the area and verify conditions using reliable data."
        )

    else:
        level = "Insufficient Evidence"
        reason = "No relevant people or vehicles detected."
        recommendation = (
            "A human assessment is required before drawing conclusions."
        )

    return {
        "damage_level": level,
        "reason": reason,
        "recommendation": recommendation
    }
