from PIL import Image
import os

src = r"C:/Users/qnftk/.gemini/antigravity/brain/d5ca8705-562a-46dc-b6af-bc99f8438724/uploaded_image_1768477507402.png"

targets = [
    {"path": r"res/icon.png", "size": (256, 256)},
    {"path": r"res/32x32.png", "size": (32, 32)},
    {"path": r"res/64x64.png", "size": (64, 64)},
    {"path": r"res/128x128.png", "size": (128, 128)},
    {"path": r"res/128x128@2x.png", "size": (256, 256)},
    {"path": r"flutter/assets/icon.png", "size": (256, 256)},
    {"path": r"flutter/assets/logo.png", "size": (256, 256)},
]

print(f"Opening source image: {src}")
try:
    img = Image.open(src)
    for t in targets:
        print(f"updating {t['path']} with size {t['size']}...")
        resized = img.resize(t['size'], Image.Resampling.LANCZOS)
        resized.save(t['path'])
        print(f"Updated {t['path']}")

except Exception as e:
    print(f"Error: {e}")
