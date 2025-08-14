import os
from PIL import Image, ImageDraw
import random

def generate_sample_images(folder, count=3):
    """Generate random images for testing."""
    os.makedirs(folder, exist_ok=True)
    for i in range(count):
        img = Image.new("RGB", (500, 500), color=(
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        ))
        draw = ImageDraw.Draw(img)
        draw.text((20, 20), f"Image {i+1}", fill="white")
        img.save(os.path.join(folder, f"sample_{i+1}.jpg"))
    print(f"✅ {count} sample images created in {folder}")

def resize_images(input_folder, output_folder, width, height, output_format=None):
    """Resize and convert images in a folder."""
    os.makedirs(output_folder, exist_ok=True)  # Ensure folder exists

    for file_name in os.listdir(input_folder):
        file_path = os.path.join(input_folder, file_name)
        if not os.path.isfile(file_path):
            continue  # Skip if not a file

        try:
            with Image.open(file_path) as img:
                img_resized = img.resize((width, height))

                save_format = output_format if output_format else img.format
                base_name, _ = os.path.splitext(file_name)
                save_path = os.path.join(output_folder, f"{base_name}.{save_format.lower()}")

                os.makedirs(os.path.dirname(save_path), exist_ok=True)  # Ensure path exists
                img_resized.save(save_path, save_format)
                print(f"✅ Saved: {save_path}")

        except Exception as e:
            print(f"❌ Error processing {file_name}: {e}")

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    INPUT_FOLDER = os.path.join(BASE_DIR, "sample_images")
    OUTPUT_FOLDER = os.path.join(BASE_DIR, "output_images")

    # Step 1: Generate test images
    generate_sample_images(INPUT_FOLDER, count=3)

    # Step 2: Resize images
    WIDTH = 300
    HEIGHT = 300
    OUTPUT_FORMAT = "PNG"  # or None to keep original
    resize_images(INPUT_FOLDER, OUTPUT_FOLDER, WIDTH, HEIGHT, OUTPUT_FORMAT)
