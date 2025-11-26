
import pytesseract
from PIL import Image
import csv
import argparse
import os

# Set up argument parser
parser = argparse.ArgumentParser(description='Extract text from an image using OCR and save to CSV.')
parser.add_argument('--image', '-i', type=str, default='image.png', help='Path to the input image file (default: image.png)')
args = parser.parse_args()

# Load the image
image_path = args.image
image = Image.open(image_path)

# Generate CSV file name based on image name
base_name = os.path.splitext(os.path.basename(image_path))[0]
csv_file = f"{base_name}.csv"

# Define the header based on the task
header = ["", "", "", "", "", ""]  # Adjust the header as needed

# Open the CSV file for writing
with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(header)

    # Process each line and write to CSV
    for line in lines:
        # Split the line into columns by whitespace
        columns = line.split()
        
        # If the line has enough columns, write it to the CSV
        if len(columns) >= 6:
            writer.writerow(columns[:6])

print(f"Data extracted from {image_path} and saved to {csv_file}.")
