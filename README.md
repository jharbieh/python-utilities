# OCR to CSV Converter

This Python script performs Optical Character Recognition (OCR) on an image file and converts the extracted text into a CSV format.

## Description

The script uses the `pytesseract` library (a Python wrapper for Google's Tesseract-OCR Engine) to extract text from an image. It then processes the extracted text by splitting it into lines and further into columns based on whitespace. The data is saved into a CSV file with a predefined header.

Key features:
- Extracts text from a PNG image (currently hardcoded as "image.png")
- Splits text into lines and columns
- Writes up to 6 columns per row to the CSV
- Outputs to "extracted_data.csv"

## Requirements

- Python 3.x
- `pytesseract` library
- `Pillow` (PIL) library
- Tesseract OCR engine installed on your system

## Installation

1. Install Python dependencies:
   ```
   pip install pytesseract pillow
   ```

2. Install Tesseract OCR:
   - On Windows: Download and install from [https://github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)
   - On macOS: `brew install tesseract`
   - On Linux: `sudo apt-get install tesseract-ocr`

3. Ensure Tesseract is in your PATH or configure the path in the script if needed.

## Usage

1. Place your image file as "image.png" in the same directory as the script.
2. Run the script:
   ```
   python ocr_to_csv.py
   ```
3. The extracted data will be saved to "extracted_data.csv".

## Customization

- Change the `image_path` variable to point to your desired image file.
- Adjust the `header` list to match your data structure.
- Modify the column splitting logic if your text format differs (currently splits by whitespace and takes up to 6 columns).

## Notes

- The script assumes the image contains tabular data that can be split by whitespace.
- For more complex OCR tasks, consider preprocessing the image or using advanced Tesseract configurations.
- Ensure the image is clear and high-resolution for better OCR accuracy.

## License

This script is provided as-is for educational and utility purposes.