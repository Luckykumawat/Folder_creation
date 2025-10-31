import os
import shutil

# Path where your images are stored
base_folder = "/Users/bci/Downloads/URBAN ARMOR 150"  # 👈 change this path

# Loop through each file in the folder
for filename in os.listdir(base_folder):
    file_path = os.path.join(base_folder, filename)

    # Skip if not a file
    if not os.path.isfile(file_path):
        continue

    # Get file name without extension
    file_name_without_ext = os.path.splitext(filename)[0]

    # Create folder with file name
    new_folder = os.path.join(base_folder, file_name_without_ext)
    os.makedirs(new_folder, exist_ok=True)

    # Move file inside that folder
    shutil.move(file_path, os.path.join(new_folder, filename))

print("✅ All images have been organized into their own folders!")
