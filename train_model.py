import os
import subprocess
import shutil

# 1. Clone YOLOv5
if not os.path.exists("yolov5"):
    subprocess.run(["git", "clone", "https://github.com/ultralytics/yolov5"])

# 2. Install requirements
subprocess.run(["pip", "install", "-r", "yolov5/requirements.txt"])

# 3. Download dataset
# if not os.path.exists("data"):
#     subprocess.run(["pip", "install", "kaggle"])
    
#     os.makedirs(os.path.expanduser("~/.kaggle"), exist_ok=True)
#     shutil.copy("kaggle.json", os.path.expanduser("~/.kaggle/kaggle.json"))
#     os.chmod(os.path.expanduser("~/.kaggle/kaggle.json"), 0o600)

#     subprocess.run(["kaggle", "datasets", "download", "-d", "andrewmvd/road-sign-detection"])
#     subprocess.run(["unzip", "road-sign-detection.zip", "-d", "data"])

# 4. Fix folders
if os.path.exists("data/annotations"):
    shutil.move("data/annotations", "data/labels")

# 5. Convert labels
from preprocessing import convert_voc_to_yolo
convert_voc_to_yolo()

# Remove XML
for f in os.listdir("data/labels"):
    if f.endswith(".xml"):
        os.remove(os.path.join("data/labels", f))

# 6. Create YAML
yaml = """path: ../data
train: images
val: images

names:
  0: trafficlight
  1: speedlimit
  2: crosswalk
  3: stop
"""
with open("yolov5/customVOC.yaml", "w") as f:
    f.write(yaml)

# 7. Train
subprocess.run([
    "python", "train.py",
    "--img", "320",
    "--batch", "16",
    "--epochs", "100",
    "--data", "customVOC.yaml",
    "--weights", "yolov5m.pt",
    "--workers", "2"
], cwd="yolov5")

print("✅ Model ready at yolov5/runs/train/exp/weights/best.pt")