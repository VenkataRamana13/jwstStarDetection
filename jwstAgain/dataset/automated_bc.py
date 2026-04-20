import cv2
import numpy as np

# Load the image
image = cv2.imread('input.jpg')

# Function to calculate perceived brightness
def get_brightness(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return np.mean(gray)

# Function to apply brightness and contrast correction
def auto_adjust_brightness_contrast(image):
    brightness_threshold = 100  # Ideal brightness value
    contrast_boost = 50  # Adjust contrast boost factor

    # Calculate perceived brightness
    perceived_brightness = get_brightness(image)
    brightness_adjustment = brightness_threshold - perceived_brightness

    # Increase contrast if brightness is too low
    contrast_adjustment = contrast_boost if perceived_brightness < brightness_threshold else 30

    # Apply adjustments
    result = np.int16(image)
    result = result * (contrast_adjustment / 127 + 1) - contrast_adjustment + brightness_adjustment
    result = np.clip(result, 0, 255)
    return np.uint8(result)

# Apply auto-adjustment
output = auto_adjust_brightness_contrast(image)

# Save and display the result
cv2.imwrite('output_auto.jpg', output)
cv2.imshow('Auto Adjusted Image', output)
cv2.waitKey(0)
cv2.destroyAllWindows()
