import numpy as np
from astropy.io import fits
from PIL import Image

def fits_to_jpg(fits_file, output_file):
    # Open the FITS file
    with fits.open(fits_file) as hdul:
        hdul.info()  # Print FITS file structure for debugging
        data = hdul[1].data  # Access the SCI HDU (HDU[1])

        # Check if data is None
        if data is None:
            raise ValueError(f"No data found in the specified HDU of {fits_file}")

    print(data.shape)
    print(data.shape[0])
    print(len(data.shape))

    # Handle 3D data: remove singleton dimensions or select the first slice
    if len(data.shape) == 4 and data.shape[0] == 1:
        data = data[0]  # Take the first slice for shape (3200, 2048)
    elif len(data.shape) == 3 and data.shape[0] == 1:
        data = data[0]  # Handle shape (1, 3200, 2048)
        
    print(data.shape)
    print(data.shape[0])
    print(len(data.shape))

    if len(data.shape) == 3 and data.shape[0] > 1:
        print(f"Processing first slice of 3D data with {data.shape[0]} slices.")
        data = data[0]  # Select the first slice (200 → 1)

    # Normalize the data to fit the 0-255 range for JPG
    data = np.nan_to_num(data)  # Handle NaN values
    data_min = np.min(data)
    data_max = np.max(data)

    if data_max == data_min:
        raise ValueError("The data array has no variation (all values are identical).")

    normalized_data = (data - data_min) / (data_max - data_min) * 255
    normalized_data = normalized_data.astype(np.uint8)  # Convert to 8-bit format

    # Create an image and save as JPG
    img = Image.fromarray(normalized_data)
    img.save(output_file, format="JPEG")
    print(f"Converted {fits_file} to {output_file}")

# Example usage
fits_to_jpg('/home/ramana/Desktop/jwst/jwstAgain/dataset/MAST_2025-02-01T1415/JWST/jw01484056001_02201_00001_nrs2/jw01484056001_02201_00001_nrs2_uncal.fits', 'output.jpg')
