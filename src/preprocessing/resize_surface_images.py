import cv2
import os

BASE_DIR = "data/surface/benchmark"
IMG_SIZE = (224,224)

for cls in os.listdir(BASE_DIR):
    cls_path = os.path.join(BASE_DIR, cls)

    if not os.path.isdir(cls_path):
        continue

    for img_name in os.listdir(cls_path):
        img_path = os.path.join(cls_path, img_name)

        img = cv2.imread(img_path)
        if img is None:
            continue

        resized_img = cv2.resize(img, IMG_SIZE)
        cv2.imwrite(img_path, resized_img)

print("Surface images resized to 224*224 successfully")