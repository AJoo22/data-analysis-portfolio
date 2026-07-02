import argparse
import os
from PIL import Image


def convert_images_to_webp(input_folder, output_folder):
    os.makedirs(output_folder, exist_ok=True)

    for file_name in os.listdir(input_folder):
        file_path = os.path.join(input_folder, file_name)

        if os.path.isfile(file_path) and file_name.lower().endswith((".jpg", ".jpeg", ".png", ".bmp", ".tiff")):
            try:
                with Image.open(file_path) as img:
                    if img.mode != "RGB":
                        img = img.convert("RGB")

                    output_file_name = os.path.splitext(file_name)[0] + ".webp"
                    output_path = os.path.join(output_folder, output_file_name)

                    img.save(output_path, "WEBP")
                    print(f"Converted: {file_name} -> {output_file_name}")
            except Exception as e:
                print(f"Failed to convert {file_name}: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Batch-convert images to WebP.")
    parser.add_argument("input_folder", nargs="?", default="images", help="Folder containing source images")
    parser.add_argument("output_folder", nargs="?", default="optimized_images", help="Folder to write .webp files to")
    args = parser.parse_args()

    convert_images_to_webp(args.input_folder, args.output_folder)
    print("Conversion completed!")
