
import unittest
import pandas as pd

from agents.damage_agent import analyse_damage
from agents.priority_agent import calculate_priority
from agents.response_agent import generate_response
from agents.vision_agent import analyse_image


class TestResQVisionAgents(unittest.TestCase):

    def test_damage_agent(self):
        detections = pd.DataFrame({
            "Object": ["person", "car"]
        })
        result = analyse_damage(detections)
        self.assertEqual(
            result["damage_level"],
            "Moderate Attention"
        )

    def test_damage_agent_empty_data(self):
        detections = pd.DataFrame(
            columns=["Object"]
        )
        result = analyse_damage(detections)
        self.assertEqual(
            result["damage_level"],
            "Unknown"
        )

    def test_damage_agent_high_attention(self):
        detections = pd.DataFrame({
            "Object": ["person", "person", "person"]
        })
        result = analyse_damage(detections)
        self.assertEqual(
            result["damage_level"],
            "High Attention"
        )

    def test_priority_agent(self):
        detections = pd.DataFrame({
            "Object": ["person", "car"]
        })
        damage = {
            "damage_level": "Moderate Attention"
        }
        result = calculate_priority(detections, damage)
        self.assertEqual(result["priority"], "Medium")
        self.assertGreater(result["score"], 0)

    def test_priority_agent_empty_data(self):
        detections = pd.DataFrame(
            columns=["Object"]
        )
        damage = {
            "damage_level": "Insufficient Evidence"
        }
        result = calculate_priority(detections, damage)
        self.assertEqual(result["priority"], "Low")

    def test_response_agent_high(self):
        result = generate_response("High")
        self.assertIsInstance(result, list)
        self.assertGreater(len(result), 0)

    def test_response_agent_medium(self):
        result = generate_response("Medium")
        self.assertIsInstance(result, list)
        self.assertGreater(len(result), 0)

    def test_response_agent_low(self):
        result = generate_response("Low")
        self.assertIsInstance(result, list)
        self.assertGreater(len(result), 0)

    def test_vision_agent_available(self):
        self.assertTrue(callable(analyse_image))


if __name__ == "__main__":
    unittest.main(verbosity=2)
