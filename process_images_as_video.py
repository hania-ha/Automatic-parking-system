import cv2
from ultralytics import YOLO
import os
import glob

model = YOLO("runs/detect/train4/weights/best.pt")
test_images_dir = "PKLot-3/test/images"
image_paths = sorted(glob.glob(os.path.join(test_images_dir, "*.jpg")))[:50]

if not image_paths:
    print(f"Error: No images found in {test_images_dir}")
    exit()

print(f"Found {len(image_paths)} images to process")

output_dir = "output_frames"
os.makedirs(output_dir, exist_ok=True)

for idx, image_path in enumerate(image_paths):
    print(f"\nProcessing {idx+1}/{len(image_paths)}: {os.path.basename(image_path)}")
    
    frame = cv2.imread(image_path)
    if frame is None:
        print(f"  Skipping - could not read image")
        continue
    
    results = model(frame, verbose=False)
    detections = results[0].boxes.xyxy.cpu().numpy() if results[0].boxes is not None and len(results[0].boxes.xyxy) > 0 else []
    classes = results[0].boxes.cls.cpu().numpy() if results[0].boxes is not None and len(results[0].boxes.cls) > 0 else []
    confidences = results[0].boxes.conf.cpu().numpy() if results[0].boxes is not None and len(results[0].boxes.conf) > 0 else []
    
    for i, box in enumerate(detections):
        x1, y1, x2, y2 = map(int, box)
        conf = confidences[i] if i < len(confidences) else 0
        cls = int(classes[i]) if i < len(classes) else 0
        
        class_names = ['empty', 'occupied']
        label = class_names[cls] if cls < len(class_names) else f"class_{cls}"
        color = (0, 255, 0) if cls == 0 else (0, 0, 255)
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        label_text = f"{label}: {conf:.2f}"
        cv2.putText(frame, label_text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4, color, 1)
    
    empty_count = sum(1 for cls in classes if cls == 0)
    occupied_count = sum(1 for cls in classes if cls == 1)
    summary_text = f"Empty: {empty_count} | Occupied: {occupied_count} | Total: {len(detections)}"
    cv2.putText(frame, summary_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    
    output_path = os.path.join(output_dir, f"frame_{idx:04d}.jpg")
    cv2.imwrite(output_path, frame)
    
    print(f"  Detected: {len(detections)} spots (Empty: {empty_count}, Occupied: {occupied_count})")

print(f"\n✓ Processing complete! Output frames saved to: {output_dir}/")
print(f"\nTo create a video from these frames, you can use:")
print(f"  ffmpeg -framerate 2 -i {output_dir}/frame_%04d.jpg -c:v libx264 -pix_fmt yuv420p output_video.mp4")
