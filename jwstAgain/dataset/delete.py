import os

def delete_mast_folders(delete_file):
    """Delete all MAST folders listed in delete_file."""
    with open(delete_file, "r") as f:
        paths = f.readlines()
    
    mast_folders = set()
    for path in paths:
        parts = path.strip().split(os.sep)
        for i, part in enumerate(parts):
            if part.startswith("MAST_"):
                mast_folder = os.sep.join(parts[:i+1])
                mast_folders.add(mast_folder)
                break
    
    for folder in mast_folders:
        if os.path.exists(folder):
            os.system(f"rm -rf {folder}")
            print(f"Deleted {folder}")
    
    print("Deletion process complete.")

# Example usage
delete_file = "to_delete.txt"
delete_mast_folders(delete_file)
