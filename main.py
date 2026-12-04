import streamlit as st
import cv2
import numpy as np
import tempfile
import time
from ultralytics import YOLO

st.set_page_config(layout="wide")

if "started" not in st.session_state:
    st.session_state.started=False

model=YOLO("model/yolov8n.pt")

def save_video(file):
    temp=tempfile.NamedTemporaryFile(delete=False)
    temp.write(file.read())
    return temp.name


# ---------------- TRAFFIC SIGNAL ----------------
def create_signal_panel(state):

    panel=np.ones((360,120,3),dtype=np.uint8)*200

    colors=[(0,0,255),(0,165,255),(0,255,0)]

    for i,color in enumerate(colors):

        y=70+i*100

        if (state=="red" and i==0) or \
           (state=="yellow" and i==1) or \
           (state=="green" and i==2):

            cv2.circle(panel,(60,y),30,color,-1)

        else:
            cv2.circle(panel,(60,y),30,(80,80,80),-1)

    return panel


# ---------------- PAGE 1 ----------------
if not st.session_state.started:

    st.title("🚦 Intelligent Traffic Monitoring System")

    lane1=st.file_uploader("Lane 1 Video",type=["mp4"])
    lane2=st.file_uploader("Lane 2 Video",type=["mp4"])
    lane3=st.file_uploader("Lane 3 Video",type=["mp4"])
    lane4=st.file_uploader("Lane 4 Video",type=["mp4"])

    if st.button("Upload and Start"):

        if lane1 and lane2 and lane3 and lane4:

            st.session_state.v1=save_video(lane1)
            st.session_state.v2=save_video(lane2)
            st.session_state.v3=save_video(lane3)
            st.session_state.v4=save_video(lane4)

            st.session_state.started=True
            st.rerun()

        else:
            st.warning("Upload all 4 videos")


# ---------------- PAGE 2 ----------------
else:

    st.title("🚦 Live Traffic Dashboard")

    caps=[
        cv2.VideoCapture(st.session_state.v1),
        cv2.VideoCapture(st.session_state.v2),
        cv2.VideoCapture(st.session_state.v3),
        cv2.VideoCapture(st.session_state.v4)
    ]

    col1,col2=st.columns(2)
    col3,col4=st.columns(2)

    slots=[col1.empty(),col2.empty(),col3.empty(),col4.empty()]

    st.markdown("---")
    st.subheader("Vehicle Statistics")

    s1,s2,s3,s4=st.columns(4)
    stat_slots=[s1.empty(),s2.empty(),s3.empty(),s4.empty()]

    active_lane=0
    signal_time=10
    last_switch=time.time()

    while True:

        frames=[]
        counts=[]
        ambulance_lane=None
        ambulance_counts=[]
        vehicle_stats=[]

        for i,cap in enumerate(caps):

            ret,frame=cap.read()

            if not ret:
                cap.set(cv2.CAP_PROP_POS_FRAMES,0)
                ret,frame=cap.read()

            frame=cv2.resize(frame,(640,360))

            results=model(frame)

            car=bus=truck=bike=ambulance=0

            for r in results:

                for box in r.boxes:

                    cls=int(box.cls[0])
                    label=model.names[cls]
                    conf=float(box.conf[0])

                    x1,y1,x2,y2=map(int,box.xyxy[0])

                    # ---------- VEHICLE TYPES ----------
                    if label=="car":
                        car+=1

                    elif label=="bus":
                        bus+=1

                    elif label=="truck":
                        truck+=1

                    elif label=="motorcycle":   # bike fix
                        bike+=1

                    # ---------- AMBULANCE HEURISTIC ----------
                    if label in ["truck","bus"] and conf>0.60:

                        if (x2-x1)>120:  # big vehicle

                            ambulance+=1
                            ambulance_lane=i

                            cv2.rectangle(frame,(x1,y1),(x2,y2),(0,0,255),3)

                            cv2.putText(frame,"Ambulance",(x1,y1-8),
                            cv2.FONT_HERSHEY_SIMPLEX,0.6,(0,0,255),2)

                    # ---------- NORMAL VEHICLE DRAW ----------
                    if label in ["car","bus","truck","motorcycle"]:

                        text=f"{label.capitalize()} {conf:.2f}"

                        cv2.rectangle(frame,(x1,y1),(x2,y2),(0,140,255),2)

                        cv2.putText(frame,text,(x1,y1-5),
                        cv2.FONT_HERSHEY_SIMPLEX,0.5,(255,255,255),2)

            total=car+bus+truck+bike

            # ---------- DENSITY ----------
            if total<10:
                density="Low"
            elif total<20:
                density="Medium"
            else:
                density="High"

            cv2.putText(frame,f"Density: {density}",
            (10,30),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,255),2)

            frames.append(frame)
            counts.append(total)
            ambulance_counts.append(ambulance)

            vehicle_stats.append((car,bus,truck,bike))

        # ---------- SIGNAL CONTROL ----------
        if ambulance_lane is not None:

            active_lane=ambulance_lane
            signal_time=15
            last_switch=time.time()

        elif time.time()-last_switch>signal_time:

            active_lane=counts.index(max(counts))
            signal_time=5+counts[active_lane]
            last_switch=time.time()

        remaining=int(signal_time-(time.time()-last_switch))

        # ---------- DISPLAY VIDEOS ----------
        for i in range(4):

            state="green" if i==active_lane else "red"

            signal_panel=create_signal_panel(state)

            frame=frames[i].copy()

            cv2.putText(frame,f"Lane {i+1}",
            (500,30),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,255),2)

            cv2.putText(frame,f"Time: {remaining}",
            (10,60),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,255),2)

            combined=np.hstack((signal_panel,frame))

            combined=cv2.cvtColor(combined,cv2.COLOR_BGR2RGB)

            slots[i].image(combined,use_container_width=True)

        # ---------- STATS PANEL ----------
        for i in range(4):

            car,bus,truck,bike=vehicle_stats[i]
            ambulance=ambulance_counts[i]

            stat_slots[i].markdown(f"""
### 🚦 Lane {i+1}

🚗 Car: **{car}**

🚌 Bus: **{bus}**

🚚 Truck: **{truck}**

🏍 Bike: **{bike}**

🚑 Ambulance: **{ambulance}**
""")

        time.sleep(0.03)