
import pytesseract
from PIL import Image
import csv

# Load the image
image_path = "image.png"
image = Image.open(image_path)

# Use pytesseract to extract text from the image
extracted_text = pytesseract.image_to_string(image)

# Split the extracted text into lines
lines = extracted_text.strip().split('\n')

# Prepare CSV file
csv_file = "extracted_data.csv"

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
