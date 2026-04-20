import os
import cv2
import numpy as np
from astropy.table import Table
import pandas as pd

# Directories
image_folder = "."  # Images are in the current directory
labels_folder = "labels"  # ECSV labels are here
output_folder = "labels_yolo"  # Output YOLO-style CSVs

# Ensure output folder exists
os.makedirs(output_folder, exist_ok=True)

# Get all .jpg image filenames
image_files = [f for f in os.listdir(image_folder) if f.endswith(".jpg")]

# Process each image
for image_file in image_files:
    base_name = image_file.split(".jpg")[0]  # Extract number or number_text
    number_part = base_name.split("_")[0]  # Extract numeric part (e.g., "158" from "158_text")

    ecsv_file = os.path.join(labels_folder, f"{number_part}.ecsv")

    # Ensure corresponding .ecsv file exists
    if not os.path.exists(ecsv_file):
        print(f"Skipping {image_file} (No corresponding {number_part}.ecsv found)")
        continue

    # Load image to get width & height
    image_path = os.path.join(image_folder, image_file)
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    if image is None:
        print(f"Skipping {image_file} (Error loading image)")
        continue

    image_height, image_width = image.shape[:2]  # Get dimensions

    # Compute dynamic brightness threshold
    image_avg_brightness = np.mean(image)  # Average pixel intensity of the image
    threshold_offset = 30  # Adjust this offset for stricter filtering
    brightness_threshold = image_avg_brightness + threshold_offset

    # Load ECSV data
    catalog = Table.read(ecsv_file, format="ascii.ecsv")

    # Extract bounding box data
    x_centroids = catalog["xcentroid"]
    y_centroids = catalog["ycentroid"]
    widths = catalog["semimajor_sigma"] * 2  # Convert sigma to full width
    heights = catalog["semiminor_sigma"] * 2  # Convert sigma to full height

    # Normalize for YOLO format
    x_centroids /= image_width
    y_centroids /= image_height
    widths /= image_width
    heights /= image_height

    # Store valid bounding boxes
    yolo_data = []

    for x, y, w, h in zip(x_centroids, y_centroids, widths, heights):
        x_start, y_start = int(x * image_width - (w * image_width) / 2), int(y * image_height - (h * image_height) / 2)
        x_end, y_end = int(x_start + w * image_width), int(y_start + h * image_height)

        # Ensure box coordinates are within image bounds
        x_start, y_start = max(0, x_start), max(0, y_start)
        x_end, y_end = min(image_width, x_end), min(image_height, y_end)

        # Extract region of interest (ROI) from the image
        box_region = image[y_start:y_end, x_start:x_end]
        
        #Skip empty regions
        if box_region.size == 0: 
            continue

        # Check if the brightest pixel in the box exceeds the threshold
        if np.max(box_region) >= brightness_threshold:
            yolo_data.append([0, x, y, w, h])  # class_id = 0 (assuming all objects are stars)

    # Convert to Pandas DataFrame
    df = pd.DataFrame(yolo_data, columns=["class_id", "x_center", "y_center", "width", "height"])

    # Save to CSV in labels_yolo folder
    output_csv_filename = os.path.join(output_folder, f"{base_name}.csv")
    df.to_csv(output_csv_filename, index=False)
    print(f"Saved {output_csv_filename} (Filtered {len(yolo_data)} bright stars)")

print("✅ Processing completed! Bright objects only.")
