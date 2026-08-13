import os

def count_images(folder):
    return len([f for f in os.listdir(folder) if f.endswith(('.jpg','.png','.jpeg'))])

train = count_images("Pothole Detection.v3i.yolov8/train/images") + \
        count_images("speed breaker.v2i.yolov8/train/images")

val = count_images("Pothole Detection.v3i.yolov8/valid/images") + \
      count_images("speed breaker.v2i.yolov8/valid/images")

test = count_images("Pothole Detection.v3i.yolov8/test/images") + \
       count_images("speed breaker.v2i.yolov8/test/images")

total = train + val + test

print("Train:", train)
print("Validation:", val)
print("Test:", test)
print("Total:", total)