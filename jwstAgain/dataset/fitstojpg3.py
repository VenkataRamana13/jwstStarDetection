import os
import numpy as np
from astropy.io import fits
from PIL import Image

def fits_to_jpg(fits_file, output_file):
    """Convert a FITS file to a JPG file."""
    with fits.open(fits_file) as hdul:
        data = hdul[1].data  # Assuming image data is in the second HDU
    
    if len(data.shape) == 3 and data.shape[0] == 1:
        data = data[0]  # Convert to 2D array
    
    data = np.nan_to_num(data)  # Handle NaN values
    normalized_data = (data - np.min(data)) / (np.max(data) - np.min(data)) * 255
    normalized_data = normalized_data.astype(np.uint8)
    
    img = Image.fromarray(normalized_data)
    img.save(output_file, format="JPEG")
    print(f"Converted {fits_file} to {output_file}")

def process_mast_folders(base_dir, output_dir, delete_list_file):
    """Process MAST folders, convert FITS to JPG, and move ECSV files."""
    os.makedirs(output_dir, exist_ok=True)
    delete_list = []
    jpg_index = 33  # Start numbering from 4

    # Loop through all potential MAST folders
    for mast_folder in sorted(os.listdir(base_dir)):
        mast_path = os.path.join(base_dir, mast_folder)
        
        # Check for nested MAST folders (e.g., MAST_YYYY-MM-DD/MAST_YYYY-MM-DD)
        if os.path.isdir(os.path.join(mast_path, mast_folder)):
            mast_path = os.path.join(mast_path, mast_folder)  # Adjust path
        
        jwst_path = os.path.join(mast_path, "JWST")
        if not os.path.isdir(jwst_path):
            continue
        
        for subfolder in os.listdir(jwst_path):
            subfolder_path = os.path.join(jwst_path, subfolder)
            if not os.path.isdir(subfolder_path):
                continue
            
            i2d_file = None
            ecsv_file = None
            
            for file in os.listdir(subfolder_path):
                if file.endswith("_i2d.fits"):
                    i2d_file = os.path.join(subfolder_path, file)
                elif file.endswith(".ecsv"):
                    ecsv_file = os.path.join(subfolder_path, file)

            # Convert FITS to JPG if _i2d.fits file exists
            if i2d_file:
                jpg_file = os.path.join(output_dir, f"{jpg_index}.jpg")
                fits_to_jpg(i2d_file, jpg_file)
                delete_list.append(i2d_file)

            # Move associated .ecsv file
            if ecsv_file:
                ecsv_output_file = os.path.join(output_dir, f"{jpg_index}.ecsv")
                os.rename(ecsv_file, ecsv_output_file)
                delete_list.append(ecsv_output_file)

            jpg_index += 1  # Increment index for next set of files

    # Write the delete list to a file
    with open(delete_list_file, "w") as f:
        for item in delete_list:
            f.write(f"{item}\n")
    
    print(f"Processing complete. Files to delete recorded in {delete_list_file}")

# Example usage
base_directory = "./"
output_directory = "unprocessed_jpgs/train"
delete_file = "to_delete.txt"
process_mast_folders(base_directory, output_directory, delete_file)
