"""Lab9 樹莓派端：推論伺服器

接收筆電傳來的照片 → 用 YOLO 偵測 → 回傳偵測結果（JSON）

執行方式（在樹莓派的 Lab9 資料夾）：
    python3 -m venv venv                          # 只需做一次
    source venv/bin/activate
    pip install -r requirements.txt               # 只需做一次，需要一段時間
    python server.py
"""
import time

import cv2
import numpy as np
from flask import Flask, jsonify, request
from ultralytics import YOLO

MODEL_PATH = "yolo26n.pt"  # Lab9-1 用預訓練模型；Lab9-3 改成自己訓練的 "best.pt"
IMGSZ = 320  # 要跟 Colab 訓練時的 imgsz 一樣
CONF = 0.5  # 信心分數低於這個值的結果不要

app = Flask(__name__)
model = YOLO(MODEL_PATH)


@app.route("/")
def index():
    # 用瀏覽器打開 http://樹莓派IP:5000/ 看到這行，代表網路是通的
    return f"Lab9 server is running, model = {MODEL_PATH}, classes = {list(model.names.values())}"


@app.route("/detect", methods=["POST"])
def detect():
    # 1. 把收到的 JPEG 解碼成圖片
    img = cv2.imdecode(np.frombuffer(request.data, np.uint8), cv2.IMREAD_COLOR)
    if img is None:
        return jsonify(error="無法解析圖片"), 400

    # 2. YOLO 推論
    start = time.time()
    result = model.predict(img, imgsz=IMGSZ, conf=CONF, verbose=False)[0]
    inference_ms = (time.time() - start) * 1000

    # 3. 整理偵測結果
    detections = []
    for box in result.boxes:
        x1, y1, x2, y2 = box.xyxy[0].tolist()  # 座標
        detections.append({
            "class_name": result.names[int(box.cls)],  # 類別名稱
            "confidence": round(float(box.conf), 3),  # 信心分數
            "x1": round(x1), "y1": round(y1), "x2": round(x2), "y2": round(y2),
        })

    print(f"{inference_ms:4.0f} ms | {len(detections)} 個物件 {[d['class_name'] for d in detections]}")
    return jsonify(detections=detections, inference_ms=round(inference_ms))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
