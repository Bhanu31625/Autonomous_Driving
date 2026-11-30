"""Module 4: Simulated vehicle control (no real vehicle is controlled)."""


class VirtualVehicleController:
    def __init__(self):
        self.current_speed = 0.0

    def update(self, decision):
        target_speed = float(decision["target_speed"])
        risk = decision["risk"]

        # Simple demonstration: virtual speed moves toward the target.
        if self.current_speed < target_speed:
            self.current_speed = min(target_speed, self.current_speed + 1.0)
            throttle = 0.3
            brake = 0.0
        elif self.current_speed > target_speed:
            self.current_speed = max(target_speed, self.current_speed - 2.0)
            throttle = 0.0
            brake = 0.4
        else:
            throttle = 0.0
            brake = 0.0

        if risk == "HIGH":
            throttle = 0.0
            brake = max(brake, 0.6)

        # Steering is not calculated from object detection in this prototype.
        steering = 0.0

        return {
            "current_speed": round(self.current_speed, 1),
            "target_speed": target_speed,
            "throttle": throttle,
            "brake": brake,
            "steering": steering,
            "status": "BRAKING" if brake > 0 else "MOVING"
        }
