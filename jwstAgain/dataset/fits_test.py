import os
import shutil

def process_mast_folders(base_dir, output_dir, delete_list_file):
    """Process MAST folders, move FITS files, and store folders to delete."""
    os.makedirs(output_dir, exist_ok=True)
    delete_list = set()  # Store main MAST folder names for deletion

    # Loop through all potential MAST folders
    for mast_folder in sorted(os.listdir(base_dir)):
        mast_path = os.path.join(base_dir, mast_folder)

        # Check for nested MAST folders (e.g., MAST_YYYY-MM-DD/MAST_YYYY-MM-DD)
        if os.path.isdir(os.path.join(mast_path, mast_folder)):
            mast_path = os.path.join(mast_path, mast_folder)  # Adjust path

        jwst_path = os.path.join(mast_path, "JWST")
        if not os.path.isdir(jwst_path):
            continue  # Skip if JWST folder doesn't exist

        moved_any_files = False  # Track if we moved any files

        # Iterate over all subfolders inside JWST
        for subfolder in os.listdir(jwst_path):
            subfolder_path = os.path.join(jwst_path, subfolder)
            if not os.path.isdir(subfolder_path):
                continue  # Skip non-directory items
            
            fits_files = [file for file in os.listdir(subfolder_path) if file.endswith(".fits")]
            non_fits_files = [file for file in os.listdir(subfolder_path) if not file.endswith(".fits")]

            # Enforce the rule: Each subfolder should contain only ONE fits file (No _i2d, .ecsv, _segm together)
            if len(fits_files) == 1 and not any(f.endswith(("_i2d.fits", ".ecsv", "_segm.fits")) for f in fits_files):
                fits_file = os.path.join(subfolder_path, fits_files[0])
                fits_output_file = os.path.join(output_dir, fits_files[0])

                # Move FITS file to the test directory
                shutil.move(fits_file, fits_output_file)
                moved_any_files = True  # Mark that files were moved

        # If at least one FITS file was moved, mark the main MAST folder for deletion
        if moved_any_files:
            delete_list.add(mast_path)

    # Write the delete list to a file (store only main MAST folder names)
    with open(delete_list_file, "w") as f:
        for folder in delete_list:
            f.write(f"{folder}\n")

    print(f"Processing complete. FITS files moved to {output_dir}.")
    print(f"Folders to delete recorded in {delete_list_file}.")

# Example usage
base_directory = "./"
output_directory = "unprocessed_jpgs/test"
delete_file = "to_delete.txt"
process_mast_folders(base_directory, output_directory, delete_file)
