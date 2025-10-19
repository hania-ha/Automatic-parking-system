import cv2
import os
import glob

print("=" * 60)
print("CREATING VIDEO FROM PROCESSED FRAMES")
print("=" * 60)

frames_dir = "output_frames"
output_video = "parking_detection_compatible.avi"
fps = 2

if not os.path.exists(frames_dir):
    print(f"\n✗ Error: '{frames_dir}' directory not found!")
    print(f"  Please run: python process_images_as_video.py")
    exit(1)

frame_files = sorted(glob.glob(os.path.join(frames_dir, "frame_*.jpg")))

if not frame_files:
    print(f"\n✗ Error: No frames found in '{frames_dir}'!")
    exit(1)

print(f"\n✓ Found {len(frame_files)} frames")

first_frame = cv2.imread(frame_files[0])
if first_frame is None:
    print(f"\n✗ Error: Could not read first frame!")
    exit(1)

height, width, _ = first_frame.shape
print(f"✓ Frame size: {width}x{height}")
print(f"✓ Video FPS: {fps}")
print(f"✓ Format: AVI (compatible)")

fourcc = cv2.VideoWriter_fourcc(*'XVID')
video_writer = cv2.VideoWriter(output_video, fourcc, fps, (width, height))

if not video_writer.isOpened():
    print(f"\n✗ Error: Could not create video writer!")
    exit(1)

print(f"\n⏳ Creating video...")

for i, frame_path in enumerate(frame_files):
    frame = cv2.imread(frame_path)
    if frame is not None:
        video_writer.write(frame)
        if (i + 1) % 10 == 0:
            print(f"  Processed {i + 1}/{len(frame_files)} frames...")
    else:
        print(f"  ⚠ Warning: Could not read {frame_path}")

video_writer.release()

file_size_mb = os.path.getsize(output_video) / (1024 * 1024)

print(f"\n✓ Video created successfully!")
print(f"✓ Output file: {output_video}")
print(f"✓ File size: {file_size_mb:.2f} MB")
print(f"✓ Duration: ~{len(frame_files)/fps:.1f} seconds")
print(f"\n{'=' * 60}")
print(f"To watch the video, run: python play_video.py")
print(f"{'=' * 60}")
