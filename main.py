"""Main file: connects and executes all five modules."""

import cv2
import config

from module1_camera_input import CameraInput
from module2_object_detection import ObjectDetector
from module3_adaptive_decision import AdaptiveDecisionEngine
from module4_virtual_vehicle_control import VirtualVehicleController
from module5_evaluation import ProjectEvaluator


def main():
    camera = None
    evaluator = ProjectEvaluator()

    try:
        print("AUTONOMOUS DRIVING PROJECT - WITHOUT CARLA")

        # Module 1
        camera = CameraInput()

        # Module 2
        detector = ObjectDetector()

        # Modules 3, 4 and 5
        decision_engine = AdaptiveDecisionEngine()
        vehicle = VirtualVehicleController()

        print("Press Q to stop the project.")

        while True:
            frame = camera.get_frame()

            if frame is None:
                print("Camera/video ended.")
                break

            # Module 2: detect road objects
            detections, display = detector.detect(frame)

            # Module 3: calculate risk
            decision = decision_engine.evaluate(detections)

            # Module 4: update virtual vehicle
            control = vehicle.update(decision)

            # Module 5: record results
            evaluator.record(decision, control)

            confidence = (
                "N/A" if decision["confidence"] is None
                else f'{decision["confidence"]:.2f}'
            )

            cv2.putText(
                display,
                f'RISK: {decision["risk"]} | CONFIDENCE: {confidence}',
                (20, 35), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0, 0, 255), 2
            )
            cv2.putText(
                display,
                f'Virtual speed: {control["current_speed"]} km/h',
                (20, 70), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (255, 255, 0), 2
            )
            cv2.putText(
                display,
                f'Throttle: {control["throttle"]} | Brake: {control["brake"]}',
                (20, 105), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (255, 255, 255), 2
            )
            cv2.putText(
                display,
                decision["reason"][:85],
                (20, 140), cv2.FONT_HERSHEY_SIMPLEX,
                0.5, (0, 255, 255), 1
            )

            cv2.imshow(config.WINDOW_NAME, display)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    except KeyboardInterrupt:
        print("Stopped by user.")
    finally:
        evaluator.save()
        if camera is not None:
            camera.close()
        cv2.destroyAllWindows()
        print("Project execution finished.")


if __name__ == "__main__":
    main()
