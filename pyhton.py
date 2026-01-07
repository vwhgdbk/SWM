import os
import shutil

def rename_jpg_files_move(source_folder, output_folder):
    """
    Move and rename JPG files sequentially from source_folder to output_folder
    
    Args:
        source_folder (str): Path to folder containing JPG files
        output_folder (str): Path to folder where renamed files will be saved
    """
    
    # Create output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created output folder: {output_folder}")
    
    # Get all JPG files from source folder
    jpg_files = [f for f in os.listdir(source_folder) 
                 if f.lower().endswith(('.jpg', '.jpeg'))]
    
    # Sort files for consistent ordering
    jpg_files.sort()
    
    if not jpg_files:
        print(f"No JPG files found in {source_folder}")
        return
    
    print(f"Found {len(jpg_files)} JPG files to rename")
    
    # Rename files sequentially
    for index, filename in enumerate(jpg_files, start=1):
        # Create new filename
        new_filename = f"img{index}.jpg"
        
        # Full paths for source and destination
        source_path = os.path.join(source_folder, filename)
        dest_path = os.path.join(output_folder, new_filename)
        
        try:
            # Move file to new location with new name
            shutil.move(source_path, dest_path)
            print(f"Renamed and moved: {filename} -> {new_filename}")
        except Exception as e:
            print(f"Error processing {filename}: {e}")
    
    print(f"\nAll files have been renamed and moved to: {output_folder}")

# Main execution - MOVING VERSION
if __name__ == "__main__":
    # Configure your paths here
    SOURCE_FOLDER = "photo"  # Folder containing original JPG files
    OUTPUT_FOLDER = "images"  # Folder where renamed files will be saved
    
    # Check if source folder exists
    if not os.path.exists(SOURCE_FOLDER):
        print(f"Error: Source folder '{SOURCE_FOLDER}' does not exist!")
        print("Please create the folder and add your JPG files to it.")
    else:
        # Run the renaming function
        rename_jpg_files_move(SOURCE_FOLDER, OUTPUT_FOLDER)