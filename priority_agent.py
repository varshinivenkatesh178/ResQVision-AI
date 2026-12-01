
def calculate_priority(detections, damage_result):

    if detections is None:
        return {
            "priority": "Unknown",
            "score": 0,
            "reason": "No detection information available."
        }

    people = 0
    vehicles = 0

    if not detections.empty:
        objects = detections["Object"].str.lower().tolist()

        people = objects.count("person")

        vehicles = sum(
            obj in ["car", "truck", "bus", "motorcycle"]
            for obj in objects
        )

    score = 0

    score += people * 15
    score += vehicles * 10

    if damage_result:
        level = damage_result.get("damage_level", "")

        if level == "High Attention":
            score += 30
        elif level == "Moderate Attention":
            score += 15

    score = min(score, 100)

    if score >= 60:
        priority = "High"
    elif score >= 25:
        priority = "Medium"
    else:
        priority = "Low"

    return {
        "priority": priority,
        "score": score,
        "reason": (
            f"{people} people and {vehicles} vehicles detected. "
            "Priority is an illustrative rule-based score."
        )
    }
