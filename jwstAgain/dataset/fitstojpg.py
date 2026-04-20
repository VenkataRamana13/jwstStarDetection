import numpy as np
from astropy.io import fits
from PIL import Image

def fits_to_jpg(fits_file, output_file):
    # Open the FITS file
    with fits.open(fits_file) as hdul:
        data = hdul[1].data  # Assuming the image data is in the primary HDU

    if len(data.shape) == 3 and data.shape[0] == 1:  # e.g., (1, 3200, 2048)
        data = data[0]  # Take the first 2D slice

    # Normalize the data to fit the 0-255 range for JPG
    data = np.nan_to_num(data)  # Handle NaN values
    normalized_data = (data - np.min(data)) / (np.max(data) - np.min(data)) * 255
    normalized_data = normalized_data.astype(np.uint8)  # Convert to 8-bit format

    # Create an image and save as JPG
    img = Image.fromarray(normalized_data)
    img.save(output_file, format="JPEG")
    print(f"Converted {fits_file} to {output_file}")

# Example usage
fits_to_jpg('unprocessed_jpgs/train/jw04212-o001_t001_nircam_clear-f090w_i2d.fits', 'unprocessed_jpgs/train/jw04212-o001_t001_nircam_clear-f090w_i2d.jpg')
