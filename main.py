from scenedetect import detect, ContentDetector
from scenedetect import split_video_ffmpeg
import os

# -----------------------------
# Configuration
# -----------------------------

# Input video
video_path = input("Enter file Path: ")

if not os.path.isfile(video_path):
    print("Error: File not found.")
    exit()

# Output folder
output_folder = "output"

# Scene detection sensitivity
# Lower = More scenes
# Higher = Fewer scenes
threshold = int(input("Give threshold for cutting scenes( Lower = More scenes, Higher = Fewer scenes. If unsure giev 30): "))

# -----------------------------
# Create output folder
# -----------------------------

os.makedirs(output_folder, exist_ok=True)

# -----------------------------
# Detect scenes
# -----------------------------

print("Detecting scenes...")

scene_list = detect(
    video_path,
    ContentDetector(threshold=threshold)
)

print(f"Detected {len(scene_list)} scenes.")

# -----------------------------
# Split video
# -----------------------------

print("Splitting video...")

split_video_ffmpeg(
    video_path,
    scene_list,
    output_dir=output_folder,
    show_progress=True
)

print(f"\nDone! Clips saved to '{output_folder}'.")