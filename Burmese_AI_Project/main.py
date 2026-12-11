
import pymupdf
import os
import pytesseract
from PIL import Image
import io

# 1. Tesseract configuration
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

os.environ["TESSDATA_PREFIX"] = (
    r"C:\Program Files\Tesseract-OCR\tessdata"
)

# 2. Textbook folder
folder_path = "textbooks"

pdf_files = [
    file for file in os.listdir(folder_path)
    if file.lower().endswith(".pdf")
]

print("Textbooks found:", pdf_files)


# 3. Extract text from PDF
def extract_text(file_path):

    document = pymupdf.open(file_path)

    print("\nPDF opened successfully!")
    print("Number of pages:", len(document))

    # Select OCR language
    filename = os.path.basename(file_path).lower()

    if "english" in filename:
        ocr_language = "eng"
    else:
        ocr_language = "mya"

    print("OCR language:", ocr_language)

    all_text = []

    for page_number, page in enumerate(document):

        print("Processing page:", page_number + 1)

        # Convert PDF page into image
        pix = page.get_pixmap(
            matrix=pymupdf.Matrix(2, 2),
            alpha=False
        )

        # Convert image into PIL format
        image = Image.open(
            io.BytesIO(pix.tobytes("png"))
        )

        # Recognize text
        text = pytesseract.image_to_string(
            image,
            lang=ocr_language
        )

        all_text.append(
            f"\n--- Page {page_number + 1} ---\n{text}"
        )

    document.close()

    return "\n".join(all_text)


# 4. Process all textbooks
os.makedirs("extracted_text", exist_ok=True)

for pdf_file in pdf_files:

    print("\n==============================")
    print("Starting:", pdf_file)

    file_path = os.path.join(folder_path, pdf_file)

    extracted_text = extract_text(file_path)

    # Save extracted text
    output_name = os.path.splitext(pdf_file)[0] + ".txt"
    output_path = os.path.join("extracted_text", output_name)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(extracted_text)

    print("Saved:", output_path)

print("\nAll textbooks processed!")

