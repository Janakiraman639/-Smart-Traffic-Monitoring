import streamlit as st
import cv2
import numpy as np
import time
from ultralytics import YOLO

st.title("🚦 Live Traffic Dashboard")

model = YOLO("yolov8n.pt")

vehicle_classes = ["car","truck","bus","motorcycle"]

def process_frame(frame,lane):

    results = model(frame)

    count = 0
    ambulance = False

    for r in results:
        for box in r.boxes:

            cls=int(box.cls[0])
            label=model.names[cls]

            x1,y1,x2,y2 = map(int,box.xyxy[0])

            if label in vehicle_classes:

                count+=1

                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

                cv2.putText(frame,label,(x1,y1-5),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,(255,255,255),2)

            if label=="ambulance":
                ambulance=True

    frame=cv2.resize(frame,(520,300))

    cv2.putText(frame,lane,(10,25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,(255,255,255),2)

    return frame,count,ambulance


cap1=cv2.VideoCapture(st.session_state.v1)
cap2=cv2.VideoCapture(st.session_state.v2)
cap3=cv2.VideoCapture(st.session_state.v3)
cap4=cv2.VideoCapture(st.session_state.v4)

placeholder = st.empty()

while True:

    r1,f1=cap1.read()
    r2,f2=cap2.read()
    r3,f3=cap3.read()
    r4,f4=cap4.read()

    if not r1 or not r2 or not r3 or not r4:
        break

    f1,c1,a1=process_frame(f1,"Lane 1")
    f2,c2,a2=process_frame(f2,"Lane 2")
    f3,c3,a3=process_frame(f3,"Lane 3")
    f4,c4,a4=process_frame(f4,"Lane 4")

    row1=np.hstack((f1,f4))
    row2=np.hstack((f2,f3))

    grid=np.vstack((row1,row2))

    placeholder.image(grid,channels="BGR")

    time.sleep(0.03)