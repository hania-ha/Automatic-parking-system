import cv2
from ultralytics import YOLO
import os
import glob

print("=" * 70)
print("PROCESSING ALL TEST IMAGES AND CREATING VIDEO")
print("=" * 70)

# Load your trained model
model = YOLO("runs/detect/train4/weights/best.pt")

# Get all test images (you can adjust the number)
test_images_dir = "PKLot-3/test/images"
num_images = 100  # Process 100 images (change to process more/less)
image_paths = sorted(glob.glob(os.path.join(test_images_dir, "*.jpg")))[:num_images]

if not image_paths:
    print(f"✗ Error: No images found in {test_images_dir}")
    exit()

print(f"✓ Found {len(image_paths)} images to process")

# Create output directory
output_dir = "video_frames"
os.makedirs(output_dir, exist_ok=True)

# Video settings
output_video = "parking_detection_full.avi"  # Using AVI format
fps = 3  # Frames per second

print(f"✓ Output directory: {output_dir}/")
print(f"✓ Video FPS: {fps}")
print(f"\n⏳ Processing images...\n")

# Initialize video writer (will be created after first frame)
video_writer = None

# Process each image
for idx, image_path in enumerate(image_paths):
    if (idx + 1) % 10 == 0:
        print(f"  Processing {idx+1}/{len(image_paths)}...")
    
    # Read the image
    frame = cv2.imread(image_path)
    if frame is None:
        continue
    
    # Initialize video writer with first frame dimensions
    if video_writer is None:
        height, width, _ = frame.shape
        fourcc = cv2.VideoWriter_fourcc(*'XVID')  # Using XVID codec for AVI
        video_writer = cv2.VideoWriter(output_video, fourcc, fps, (width, height))
        print(f"✓ Video size: {width}x{height}")
        print(f"✓ Format: AVI (compatible)\n")
    
    # Run YOLO detection
    results = model(frame, verbose=False)
    
    # Extract detected boxes
    detections = results[0].boxes.xyxy.cpu().numpy() if results[0].boxes is not None and len(results[0].boxes.xyxy) > 0 else []
    classes = results[0].boxes.cls.cpu().numpy() if results[0].boxes is not None and len(results[0].boxes.cls) > 0 else []
    confidences = results[0].boxes.conf.cpu().numpy() if results[0].boxes is not None and len(results[0].boxes.conf) > 0 else []
    
    # Draw detections
    for i, box in enumerate(detections):
        x1, y1, x2, y2 = map(int, box)
        conf = confidences[i] if i < len(confidences) else 0
        cls = int(classes[i]) if i < len(classes) else 0
        
        # Class names
        class_names = ['empty', 'occupied']
        label = class_names[cls] if cls < len(class_names) else f"class_{cls}"
        
        # Color: Green for empty, Red for occupied
        color = (0, 255, 0) if cls == 0 else (0, 0, 255)
        
        # Draw rectangle and label
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
        label_text = f"{label}: {conf:.2f}"
        cv2.putText(frame, label_text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.4, color, 1)
    
    # Count spots
    empty_count = sum(1 for cls in classes if cls == 0)
    occupied_count = sum(1 for cls in classes if cls == 1)
    
    # Add summary overlay
    summary_text = f"Empty: {empty_count} | Occupied: {occupied_count} | Total: {len(detections)}"
    cv2.putText(frame, summary_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    
    # Add frame number
    frame_text = f"Frame: {idx+1}/{len(image_paths)}"
    cv2.putText(frame, frame_text, (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    # Write frame to video
    video_writer.write(frame)

# Release video writer
if video_writer is not None:
    video_writer.release()

print(f"\n{'=' * 70}")
print(f"✓ Video created successfully!")
print(f"✓ Output file: {output_video}")
print(f"✓ Total frames: {len(image_paths)}")
print(f"✓ Duration: ~{len(image_paths)/fps:.1f} seconds")
print(f"{'=' * 70}")
print(f"\nTo watch the video, run: python play_video.py")
print(f"Or manually open: {output_video}")
print(f"{'=' * 70}")
