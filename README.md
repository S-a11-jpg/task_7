


# 🖼️ Image Resizer Tool (with Auto Sample Images)

## 📌 Overview
This Python-based **Image Resizer Tool** allows you to:
- **Resize images in bulk** from a folder.
- **Convert image formats** (e.g., JPG → PNG).
- **Automatically create sample images** if you don’t have any test images.
- **Avoid errors** with built-in folder creation and error handling.

---

## 🚀 Features
1. **Batch Processing** – Resize multiple images at once.
2. **Format Conversion** – Convert between formats like JPG, PNG, etc.
3. **Auto Sample Images** – Creates random test images if none exist.
4. **Error Handling** – Skips unsupported/corrupted files without stopping.
5. **Cross-Platform Paths** – Works on Windows, Mac, and Linux.
6. **Automatic Folder Creation** – Ensures both input and output folders exist before processing.

---

## 🛠️ Technologies Used
- **Python 3.8+**
- **Pillow (PIL)** – For image creation, resizing, and format conversion.
- **OS Module** – For file and folder handling.

---

## 📂 Project Structure
```

task\_7/
│── resizer.py
│── requirements.txt
│── README.md
│── sample\_images/     # Auto-created with random images
│── output\_images/     # Auto-created for resized images

````

---

## 📥 Installation
1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/image_resizer.git
   cd image_resizer


2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Usage

1. **Run the script**:

   ```bash
   python resizer.py

2. The script will:

   * Create a `sample_images/` folder (if it doesn’t exist).
   * Generate **3 random test images**.
   * Create an `output_images/` folder for resized images.
   * Resize all images to **300x300** pixels.
   * Save them in PNG format (can be changed).

3. **Change settings** in `resizer.py`:

   ```python
   WIDTH = 300
   HEIGHT = 300
   OUTPUT_FORMAT = "PNG"  # or None to keep original format
   ```


## 🔄 Example Workflow

1. Script generates:

   ```
   sample_images/sample_1.jpg
   sample_images/sample_2.jpg
   sample_images/sample_3.jpg
   ```
2. Resized images saved as:

   ```
   output_images/sample_1.png
   output_images/sample_2.png
   output_images/sample_3.png
   ```

---

## ❓ FAQ

**Q:** What is Pillow?
**A:** Pillow is a Python Imaging Library used for opening, manipulating, and saving image files.

**Q:** How to keep the original format?
**A:** Set:

```python
OUTPUT_FORMAT = None
```

**Q:** Can I use my own images?
**A:** Yes, just put them in the `sample_images/` folder and run the script.

---

## 🔮 Future Improvements

* Add a **GUI version** using Tkinter or PyQt.
* Add **percentage-based resizing** instead of fixed dimensions.
* Support **drag-and-drop** folder input.

---

## 📝 License

This project is licensed under the MIT License.
Feel free to use and modify it.

---

**👨‍💻 Author:** Sumit Gupta


```
