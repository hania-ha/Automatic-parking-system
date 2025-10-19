# 🚗 Parking Lot Tracker - Car Tracking + Occupancy Detection

A working parking lot detection system using YOLOv8 that detects and classifies parking spots as empty or occupied.

---

## ✅ What's Working

- ✓ Trained YOLOv8 model detecting ~100+ parking spots per image
- ✓ Empty/Occupied classification with confidence scores
- ✓ Video output from test images
- ✓ Single image testing
- ✓ Batch processing

---

## 🚀 Quick Start

### 1. Test on Single Image
```bash
python test_single_image.py
```
**Output:** `output_single_image.jpg`

### 2. Process Multiple Images
```bash
python process_images_as_video.py
```
**Output:** 50 annotated frames in `output_frames/`

### 3. Create Video
```bash
python create_video.py
```
**Output:** `parking_detection_compatible.avi`

### 4. Watch Video
```bash
python play_video.py
```
Opens the video in your default player.

---

## 📁 Project Files

### Scripts (4 files only)
1. `test_single_image.py` - Test detection on one image
2. `process_images_as_video.py` - Process 50 test images
3. `create_video.py` - Create video from frames
4. `play_video.py` - Open video in player

**Optional:**
- `process_all_images_video.py` - Process 100+ images and create video directly

### Model & Data
- `runs/detect/train4/weights/best.pt` - Your trained YOLOv8 model
- `PKLot-3/` - Dataset with 1,229 test images
- `yolov8n.pt` - Base YOLOv8 model

### Outputs
- `output_single_image.jpg` - Single image result
- `output_frames/` - 50 annotated frames
- `parking_detection_compatible.avi` - Video output (2.05 MB)

---

## 📊 Results

### Detection Performance
- **Spots detected per image:** ~103 parking spots
- **Classification:** Empty (green) vs Occupied (red)
- **Confidence scores:** Displayed on each detection
- **Format:** AVI video, JPG images

### Example Output
```
Empty: 5 | Occupied: 100 | Total: 105
```

---

## 🎬 Video Output

The video shows:
- 🟢 **Green boxes** = Empty parking spots
- 🔴 **Red boxes** = Occupied parking spots
- 📝 **Labels** = Confidence scores (e.g., "empty: 0.95")
- 📈 **Statistics** = Real-time empty/occupied count

**Video specs:**
- Format: AVI (XVID codec)
- Duration: ~25 seconds
- FPS: 2 frames per second
- Size: 2.05 MB

---

## ⚙️ Customization

### Change Video Speed
Edit `create_video.py` line 12:
```python
fps = 2   # Slower (2 frames/sec)
fps = 5   # Faster (5 frames/sec)
```

### Process More Images
Edit `process_images_as_video.py` line 10:
```python
image_paths = sorted(glob.glob(...))[:100]  # Process 100 images
```

### Use Different Model
Edit any script line 5:
```python
model = YOLO("runs/detect/train3/weights/best.pt")  # Use different trained model
```

---

## 🔧 Troubleshooting

### Video won't play?
- Install **VLC Media Player** (free, plays all formats)
- Or use Windows Media Player
- File: `parking_detection_compatible.avi`

### Want to see individual frames?
- Browse `output_frames/` folder
- Open any `frame_XXXX.jpg` file

### Need to retrain model?
- Dataset is in `PKLot-3/`
- Use `download_dataset.py` if needed

---

## 📈 Dataset Info

- **Name:** PKLot-3 (Parking Lot Dataset)
- **Test images:** 1,229 images
- **Image size:** 416x416 pixels
- **Source:** Real parking lot surveillance cameras
- **Date range:** September 2012 - April 2013

---

## ✨ Success!

Your parking lot detection system is fully operational! 🎉

**To watch your results:**
```bash
python play_video.py
```
