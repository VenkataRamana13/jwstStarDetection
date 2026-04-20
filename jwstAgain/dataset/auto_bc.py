import cv2
import numpy as np

def preprocess_jpg(image_path, output_path):
    """Enhance brightness and contrast for computer vision processing."""
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    # Step 1: CLAHE (Adaptive Histogram Equalization)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(img)

    # Step 2: Gamma Correction
    gamma = 1.2
    inv_gamma = 1.0 / gamma
    table = np.array([((i / 255.0) ** inv_gamma) * 255 for i in range(256)]).astype("uint8")
    gamma_corrected = cv2.LUT(enhanced, table)

    cv2.imwrite(output_path, gamma_corrected)
    print(f"Preprocessed image saved: {output_path}")

preprocess_jpg("unprocessed_jpgs/train/1.jpg", "processed_jpgs/1.jpg")
