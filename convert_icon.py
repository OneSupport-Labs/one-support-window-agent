from PIL import Image
import os

src = r"C:/Users/qnftk/.gemini/antigravity/brain/d5ca8705-562a-46dc-b6af-bc99f8438724/uploaded_image_1768477507402.png"
dst = r"res/icon.ico"

print(f"Converting {src} to {dst}...")
try:
    img = Image.open(src)
    # Ensure directory exists but it should
    img.save(dst, format='ICO', sizes=[(256, 256)])
    print("Conversion complete.")
except Exception as e:
    print(f"Error: {e}")
