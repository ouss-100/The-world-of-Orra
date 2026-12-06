
import cv2
import os
import re
import glob
import numpy as np
from PIL import Image

# Configuration
FRAME_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(FRAME_DIR, "animations")

FPS = 12
SCALE = 2
BACKGROUND = (35, 35, 35)  # Dark gray

os.makedirs(OUTPUT_DIR, exist_ok=True)


def natural_sort_key(path):
    filename = os.path.basename(path)
    return [
        int(part) if part.isdigit() else part.lower()
        for part in re.split(r'(\d+)', filename)
    ]


def load_frame(path, canvas_size):
    image = Image.open(path).convert("RGBA")

    # Preserve proportions
    image.thumbnail(canvas_size, Image.Resampling.LANCZOS)

    canvas = Image.new("RGBA", canvas_size, (0, 0, 0, 0))

    x = (canvas_size[0] - image.width) // 2
    y = (canvas_size[1] - image.height) // 2

    canvas.alpha_composite(image, (x, y))

    rgba = np.array(canvas)
    rgb = rgba[:, :, :3]
    alpha = rgba[:, :, 3:4] / 255.0

    background = np.full_like(rgb, BACKGROUND)

    result = (
        rgb * alpha + background * (1 - alpha)
    ).astype(np.uint8)

    return cv2.cvtColor(result, cv2.COLOR_RGB2BGR)


def create_video(name, files):
    if not files:
        return

    # Determine canvas size from first frame
    first = Image.open(files[0]).convert("RGBA")
    width, height = first.size

    canvas_size = (width * SCALE, height * SCALE)

    output_path = os.path.join(
        OUTPUT_DIR, f"G1_MIRA_{name}.mp4"
    )

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    writer = cv2.VideoWriter(
        output_path,
        fourcc,
        FPS,
        canvas_size
    )

    if not writer.isOpened():
        print(f"Could not create: {output_path}")
        return

    for file in files:
        frame = load_frame(file, canvas_size)
        writer.write(frame)

    writer.release()

    print(f"Created: {output_path} ({len(files)} frames)")


# Animation groups
animations = {
    "run": "G1_MIRA_run_*.png",
    "jump": "G1_MIRA_jump_*.png",
    "dodge": "G1_MIRA_dodge_*.png",
    "death": "G1_MIRA_death_*.png",
    "parry": "G1_MIRA_parry_*.png",
    "revive": "G1_MIRA_revive_*.png",
    "echo_record": "G1_MIRA_echo_record_*.png",
    "interact": "G1_MIRA_interact_*.png",
}

for animation_name, pattern in animations.items():

    files = glob.glob(os.path.join(FRAME_DIR, pattern))
    files.sort(key=natural_sort_key)

    create_video(animation_name, files)

print("\nAll animations exported to:", OUTPUT_DIR)
