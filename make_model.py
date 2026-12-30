# Run once on a laptop (no GPU needed): pip install ultralytics onnx
import json, shutil
from ultralytics import YOLO
m = YOLO("yolov8n-oiv7.pt")  # pretrained on Open Images V7, downloads itself
shutil.copy(m.export(format="onnx", imgsz=416, opset=12), "model.onnx")
json.dump([m.names[i] for i in range(len(m.names))], open("classes.json", "w"))
print("Done: upload model.onnx and classes.json next to index.html")
