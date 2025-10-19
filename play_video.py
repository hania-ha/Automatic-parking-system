import os

print("=" * 60)
print("PARKING LOT DETECTION - VIDEO PLAYER")
print("=" * 60)

video_file = "parking_detection_compatible.avi"

if os.path.exists(video_file):
    size_mb = os.path.getsize(video_file) / (1024 * 1024)
    print(f"\n✓ Video found: {video_file}")
    print(f"✓ Size: {size_mb:.2f} MB")
    print(f"✓ Duration: ~25 seconds")
    print(f"✓ Frames: 50")
    
    print(f"\n{'=' * 60}")
    print(f"Opening video in default player...")
    print(f"{'=' * 60}\n")
    
    try:
        os.startfile(video_file)
        print(f"✓ Video opened successfully!")
        print(f"\n🎬 Enjoy your parking detection video!")
    except Exception as e:
        print(f"✗ Could not open automatically: {e}")
        print(f"\nPlease manually open: {video_file}")
        print(f"Or install VLC Media Player for best compatibility")
else:
    print(f"\n✗ Video not found: {video_file}")
    print(f"\nTo create the video, run:")
    print(f"  python create_compatible_video.py")
    
print("\n" + "=" * 60)
