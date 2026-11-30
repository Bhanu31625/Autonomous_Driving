"""Module 3: Classify perception uncertainty and select a safe target speed."""

import config


class AdaptiveDecisionEngine:
    def evaluate(self, detections):
        # For this simple prototype, use the lowest confidence detected.
        if not detections:
            return {
                "risk": "MEDIUM",
                "confidence": None,
                "target_speed": config.MEDIUM_RISK_SPEED,
                "reason": "No relevant object detected; proceed cautiously."
            }

        confidence = min(item["confidence"] for item in detections)

        if confidence < config.HIGH_RISK_CONFIDENCE:
            return {
                "risk": "HIGH",
                "confidence": confidence,
                "target_speed": config.HIGH_RISK_SPEED,
                "reason": "Low detection confidence: slow down and brake."
            }

        if confidence < config.MEDIUM_RISK_CONFIDENCE:
            return {
                "risk": "MEDIUM",
                "confidence": confidence,
                "target_speed": config.MEDIUM_RISK_SPEED,
                "reason": "Uncertain detection: reduce speed."
            }

        return {
            "risk": "LOW",
            "confidence": confidence,
            "target_speed": config.LOW_RISK_SPEED,
            "reason": "Detection confidence is acceptable."
        }
