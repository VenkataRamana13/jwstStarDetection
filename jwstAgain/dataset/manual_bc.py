import cv2
import numpy as np

# Load the image
image = cv2.imread('input.jpg')

# Function to apply brightness and contrast changes
def adjust_brightness_contrast(image, brightness=0, contrast=0):
    result = np.int16(image)
    result = result * (contrast / 127 + 1) - contrast + brightness
    result = np.clip(result, 0, 255)
    return np.uint8(result)

# Set manual brightness and contrast values (-127 to 127)
brightness = 50  # Increase brightness (positive values)
contrast = 30    # Increase contrast (positive values)

# Apply adjustments
output = adjust_brightness_contrast(image, brightness, contrast)

# Save and display the result
cv2.imwrite('output_manual.jpg', output)
cv2.imshow('Adjusted Image', output)
cv2.waitKey(0)
cv2.destroyAllWindows()
