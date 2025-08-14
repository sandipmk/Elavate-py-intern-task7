from PIL import Image
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def resize_images(input_dir, output_dir, size, output_format="JPEG", quality=85):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    valid_ext = (".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff")

    for filename in os.listdir(input_dir):
        if filename.lower().endswith(valid_ext):
            try:
                with Image.open(os.path.join(input_dir, filename)) as img:
                    # Convert to RGB if saving as JPEG (removes alpha)
                    if output_format.upper() == "JPEG":
                        img = img.convert("RGB")

                    img.thumbnail(size, Image.LANCZOS)
                    name_without_ext = os.path.splitext(filename)[0]
                    save_path = os.path.join(output_dir, f"{name_without_ext}.{output_format.lower()}")
                    img.save(save_path, output_format, quality=quality)
                    print(f" Resized & saved: {save_path}")
            except Exception as e:
                print(f"Cannot process {filename}: {e}")

if __name__ == "__main__":
    input_folder = os.path.join(BASE_DIR, "input_images")
    output_folder = os.path.join(BASE_DIR, "output_images")
    width, height = 800, 600

    if not os.path.exists(input_folder):
        os.makedirs(input_folder)
        dummy_image = Image.new('RGB', (1024, 768), color='red')
        dummy_image.save(os.path.join(input_folder, "sample_image.png"))

    print(f"Resizing images from '{input_folder}' to max {width}x{height} and saving to '{output_folder}'")
    resize_images(input_folder, output_folder, (width, height), output_format="JPEG", quality=85)
    print(" Done!  ")
