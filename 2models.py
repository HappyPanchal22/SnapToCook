from ultralytics import YOLO
import cv2
import matplotlib.pyplot as plt

# Paths to your models
model1_path = r"D:\Smart Recipe Recommender\Models\best.pt"
model2_path = r"D:\Smart Recipe Recommender\Models\yolo_fruits_and_vegetables_v3.pt"


# Load the models
model1 = YOLO(model1_path)
model2 = YOLO(model2_path)

# Test image
image_path = r"D:\Smart Recipe Recommender\sample1.png"

# Run inference on CPU for safety
results1 = model1.predict(source=image_path, device="cpu", conf=0.25)
results2 = model2.predict(source=image_path, device="cpu", conf=0.25)

# Function to extract classes from YOLO results
def extract_classes(results, model):
    detected_classes = set()
    for cls in results[0].boxes.cls:
        detected_classes.add(model.names[int(cls)])
    return detected_classes

# Get detected classes from both models
classes1 = extract_classes(results1, model1)
classes2 = extract_classes(results2, model2)

# Union of both class sets
all_classes = classes1.union(classes2)
print("Union of detected classes:", all_classes)

# Annotate and display images from both models
annotated1 = cv2.cvtColor(results1[0].plot(), cv2.COLOR_BGR2RGB)
annotated2 = cv2.cvtColor(results2[0].plot(), cv2.COLOR_BGR2RGB)

plt.figure(figsize=(14, 6))

plt.subplot(1, 2, 1)
plt.title("Model 1 Detections")
plt.imshow(annotated1)
plt.axis('off')

plt.subplot(1, 2, 2)
plt.title("Model 2 Detections")
plt.imshow(annotated2)
plt.axis('off')

plt.show()
