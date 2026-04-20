import os
import zipfile

# Path to the directory containing the zip files
zip_folder = "/home/ramana/Desktop/jwst/jwstAgain/dataset"
os.chdir(zip_folder)

# Loop through all .zip files in the directory
for file in os.listdir(zip_folder):
    if file.endswith(".zip"):
        # Create a folder based on the zip file name (without .zip extension)
        folder_name = os.path.splitext(file)[0]
        os.makedirs(folder_name, exist_ok=True)  # Create directory if it doesn't exist

        # Extract the zip file into the corresponding folder
        with zipfile.ZipFile(file, 'r') as zip_ref:
            zip_ref.extractall(folder_name)
        print(f"Extracted {file} into {folder_name}/")

