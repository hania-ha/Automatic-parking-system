import cv2
from ultralytics import YOLO
import os

model = YOLO("runs/detect/train4/weights/best.pt")
test_image_path = "PKLot-3/test/images/2012-09-12_10_05_57_jpg.rf.48964a4c627a8129820e8faa1b3ba1b3.jpg"

if not os.path.exists(test_image_path):
    print(f"Error: Image not found at {test_image_path}")
    exit()

frame = cv2.imread(test_image_path)
if frame is None:
    print(f"Error: Could not read image from {test_image_path}")
    exit()

print(f"Processing image: {test_image_path}")
print(f"Image shape: {frame.shape}")

results = model(frame, verbose=True)
detections = results[0].boxes.xyxy.cpu().numpy() if results[0].boxes is not None and len(results[0].boxes.xyxy) > 0 else []
classes = results[0].boxes.cls.cpu().numpy() if results[0].boxes is not None and len(results[0].boxes.cls) > 0 else []
confidences = results[0].boxes.conf.cpu().numpy() if results[0].boxes is not None and len(results[0].boxes.conf) > 0 else []

print(f"\nDetected {len(detections)} parking spots")

for i, box in enumerate(detections):
    x1, y1, x2, y2 = map(int, box)
    conf = confidences[i] if i < len(confidences) else 0
    cls = int(classes[i]) if i < len(classes) else 0
    
    class_names = ['empty', 'occupied']
    label = class_names[cls] if cls < len(class_names) else f"class_{cls}"
    color = (0, 255, 0) if cls == 0 else (0, 0, 255)
    
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
    label_text = f"{label}: {conf:.2f}"
    cv2.putText(frame, label_text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

empty_count = sum(1 for cls in classes if cls == 0)
occupied_count = sum(1 for cls in classes if cls == 1)
summary_text = f"Empty: {empty_count} | Occupied: {occupied_count} | Total: {len(detections)}"
cv2.putText(frame, summary_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

output_path = "output_single_image.jpg"
cv2.imwrite(output_path, frame)
print(f"\n✓ Output saved to: {output_path}")
print(f"✓ Detection complete!")
print(f"\nSummary:")
print(f"  - Empty spots: {empty_count}")
print(f"  - Occupied spots: {occupied_count}")
print(f"  - Total detected: {len(detections)}")
try:
    cv2.imshow("Parking Lot Detection", frame)
    print("\nPress any key to close the window...")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
except:
    print("\nNote: Could not display image window. Please open the saved image file.")
