import streamlit as st
from ultralytics import YOLO
from PIL import Image

st.set_page_config(page_title="SmartRoadGuard", layout="wide")

# Title of page
st.title("🛣️ SmartRoadGuard")
st.subheader("🤖 AI-Based Pothole & Speed Breaker Detection")

st.markdown("---")
st.markdown("### 🚧 Smart Road Damage Detection System")
st.markdown(
    "AI-powered detection of **Potholes** and **Speed Breakers** for safer roads"
)
st.markdown("---")

# Load the trained model
model = YOLO("models/road_damage_best8.pt")

# Upload an image
uploaded_file = st.file_uploader(
    "Upload a road image",
    type=["jpg", "jpeg", "png"]
)

# When an image is uploaded
if uploaded_file is not None:

    confidence = st.slider(
        "Detection Confidence Threshold",
        min_value=0.1,
        max_value=1.0,
        value=0.25,
        step=0.05
    )

    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image")

    if st.button("🔍 Detect Road Damage"):

        results = model(
            image,
            conf=confidence,
            imgsz=832,
            augment=True
        )

        boxes = results[0].boxes
        result_img = results[0].plot()

        if boxes is None or len(boxes) == 0:
            st.warning(
                f"No reliable road damage detected "
                f"(confidence < {confidence})"
            )
        else:
            col1, col2 = st.columns(2)

            with col1:
                st.image(
                    image,
                    caption="Uploaded Image",
                    width=500
                )

            with col2:
                st.image(
                    result_img,
                    caption="Detection Result",
                    width=500
                )

            st.success("✅ Analysis Completed Successfully!")

            st.markdown("---")
            st.subheader("📊 Detection Summary")

            for box in boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                class_name = model.names[cls_id]

                st.write(f"{class_name.upper()} detected")
                st.progress(conf)
                st.write(f"Confidence: **{conf:.2f}**")