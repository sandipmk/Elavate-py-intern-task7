# Elevate Lab Python Internship — Task 7 -> Image Resizer Tool

## 📋 Task Overview
**This project automates the process of resizing and converting images in bulk using Python’s Pillow (PIL) library.  
It processes all images from an input folder, resizes them while maintaining aspect ratio, and saves them in an output folder in the desired format (e.g., JPEG, PNG, WebP).  
This helps in optimizing image sizes for faster website loading, storage saving, or preparing images for specific resolutions.**

---
**Objective**:
  - Resize and convert multiple images automatically.

---

**Key Concepts**:
  - Pillow (PIL)
  - Image processing
  - Automation with Python
  - File handling with `os`

---

## 📚 Approach

1. **Set up folder paths**:
   - `input_images` → contains original images.
   - `output_images` → stores processed images.

2. **Read images from the input folder**:
   - Use `os.listdir()` to loop through all files.
   - Filter only valid image file extensions.

3. **Open and resize images**:
   - Use `Image.open()` from Pillow to open each image.
   - Convert images to `"RGB"` mode if saving as JPEG (to avoid transparency issues).
   - Use `thumbnail()` with `Image.LANCZOS` to resize while keeping aspect ratio.

4. **Save processed images**:
   - Create output filenames with the desired format.
   - Save with chosen quality settings.

5. **Automation & Error Handling**:
   - Automatically create `input_images` and `output_images` folders if they don’t exist.
   - Skip non-image files and show clear error messages.

---

## 🛠 Tools Used

- **Python** – Main programming language.
- **Pillow (PIL)** – For image processing.
- **os** – For file and folder handling.

---

## 📂 Folder Structure
```
task 7 - img resizer/
│
├── image_resizer.py       # Main script
├── input_images/          # Folder containing original images
├── output_images/         # Folder for resized images
└── README.md              # Project documentation
```

---

## ▶ How to Run

1. **Install dependencies**:
   ```bash
   pip install Pillow
   ```

2. **Place images** inside the `input_images` folder.

3. **Run the script**:
   ```bash
   python image_resizer.py
   ```

4. **Find resized images** in the `output_images` folder.

---

