import cv2
import os
import numpy as np
from skimage.feature import local_binary_pattern

radius = 1
points = 8*radius

def extract_lbp_features(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return None
    
    image = cv2.resize(image, (128,128))
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    lbp = local_binary_pattern(gray, points, radius, method="uniform")

    hist, _= np.histogram(
        lbp.ravel(),
        bins=np.arange(0, points + 3),
        range=(0, points+2)
    )

    hist = hist.astype("float")
    hist /= (hist.sum() + 1e-6)

    return hist

X = []
y = []

dataset_path = "data/surface/benchmark"

for label, category in enumerate(["asphalt", "gravel"]):
    folder_path = os.path.join(dataset_path, category)

    for file in os.listdir(folder_path):
        image_path = os.path.join(folder_path, file)

        features = extract_lbp_features(image_path)

        if features is not None:
            X.append(features)
            y.append(label)

print("Feature Extraction Completed")
print("Total Image Processed:", len(X))
print("Feature Vector Length:", len(X[0]))