import easyocr
import os

image_path = "book_cover.jpg"

if not os.path.exists(image_path):
    print(f"File not found: {image_path}")
    print("Available files:")
    for name in sorted(os.listdir(".")):
        print(" -", name)
else:
    reader = easyocr.Reader(['en'])
    result = reader.readtext(image_path)
    print(result)