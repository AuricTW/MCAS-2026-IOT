"""Lab9 筆電端：開筆電鏡頭，把畫面傳給樹莓派偵測，再把結果畫在畫面上

執行方式（在你的筆電，不是樹莓派）：
    先把這個 client.py 複製到筆電的課程資料夾（從 GitHub 或樹莓派，同 Lab5）
    py -m pip install opencv-python requests
    py client.py
    （Mac 把 py 換成 python3）

筆電和樹莓派要連在同一個網路（例如同一個手機熱點）。
"""
import os
import time

import cv2
import requests

PI_IP = "192.168.x.x"  # 改成你的樹莓派 IP（在樹莓派輸入 hostname -I 查詢）
URL = f"http://{PI_IP}:5000/detect"

# Windows 用 DirectShow 開鏡頭比較快
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW) if os.name == "nt" else cv2.VideoCapture(0)
if not cap.isOpened():
    raise SystemExit("打不開鏡頭：請確認沒有其他程式（Teams、Meet、Colab）正在使用鏡頭")

print("按 q 結束")
while True:
    ok, frame = cap.read()
    if not ok:
        break

    # 1. 縮小成寬 640 再傳，傳輸比較快
    h, w = frame.shape[:2]
    frame = cv2.resize(frame, (640, int(h * 640 / w)))
    _, jpg = cv2.imencode(".jpg", frame, [cv2.IMWRITE_JPEG_QUALITY, 80])

    # 2. 傳給樹莓派，等它回傳偵測結果
    start = time.time()
    try:
        resp = requests.post(URL, data=jpg.tobytes(), headers={"Content-Type": "image/jpeg"}, timeout=10)
        data = resp.json()
    except requests.RequestException as e:
        print("連不到樹莓派，請確認 IP 和 server.py 有沒有在跑：", e)
        time.sleep(1)
        continue
    total_ms = (time.time() - start) * 1000

    # 3. 把框和類別畫上去
    for d in data["detections"]:
        cv2.rectangle(frame, (d["x1"], d["y1"]), (d["x2"], d["y2"]), (0, 255, 0), 2)
        label = f"{d['class_name']} {d['confidence']:.2f}"
        cv2.putText(frame, label, (d["x1"], max(d["y1"] - 8, 20)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    info = f"Pi inference {data['inference_ms']} ms | round trip {total_ms:.0f} ms"
    cv2.putText(frame, info, (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
    cv2.imshow("Lab9", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
