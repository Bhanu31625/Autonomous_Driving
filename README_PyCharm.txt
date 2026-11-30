AUTONOMOUS-DRIVING PERCEPTION AND PLANNING UNDER UNCERTAINTY
NO-CARLA PYCHARM VERSION

This version does not use CARLA. It uses a webcam or video file as its input.
The vehicle control is only simulated with virtual speed, throttle and brake
values. It does not control a real vehicle.

PROJECT FILES
main.py                           Runs the complete project
config.py                         Project settings
module1_camera_input.py           Webcam/video input using OpenCV
module2_object_detection.py       YOLOv8 object detection
module3_adaptive_decision.py      Confidence-based risk decision
module4_virtual_vehicle_control.py Simulated speed/throttle/brake
module5_evaluation.py             CSV evaluation and risk counts

PYCHARM SETUP
1. Extract this ZIP file.
2. Open the extracted folder in PyCharm.
3. Use Python 3.10 or newer.
4. Open PyCharm Terminal and run:
       python -m pip install -r requirements.txt
5. Open main.py and click Run.
6. Allow PyCharm to use your webcam if Windows asks for permission.
7. The first run downloads yolov8n.pt automatically if it is not present.
   Internet access is needed for that first download.
8. Press Q in the camera window to stop.

WEBCAM OR VIDEO
In config.py:
    CAMERA_SOURCE = 0
uses the default webcam.

To use a video file:
    CAMERA_SOURCE = "road_video.mp4"
Put the video in the project folder or provide its full path.

OUTPUT
The results are saved in:
    results/evaluation.csv

LIMITATIONS
- No CARLA or real vehicle is used.
- Virtual speed/throttle/brake are demonstration values, not measured vehicle
  dynamics.
- This version uses YOLO detection confidence as a simple uncertainty signal.
  Confidence is not a calibrated measure of road safety.
- A camera-only YOLO detector does not estimate reliable distance to objects.
- It does not implement lane detection, path planning or steering control.
- It is a learning prototype, not a road-ready autonomous-driving system.
