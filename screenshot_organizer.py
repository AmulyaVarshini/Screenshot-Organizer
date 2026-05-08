import os
import shutil
from datetime import datetime

# Folder containing screenshots
SOURCE_FOLDER = "screenshots"

# Supported image formats
IMAGE_EXTENSIONS = [".png", ".jpg", ".jpeg"]

# Category keywords
CATEGORIES = {
    "Projects": ["project", "code", "github"],
    "Notes": ["note", "class", "study"],
    "Others": []
}

# Create category folders if they don't exist
for category in CATEGORIES:
    os.makedirs(category, exist_ok=True)

# Check if source folder exists
if not os.path.exists(SOURCE_FOLDER):
    print(f"Folder '{SOURCE_FOLDER}' not found.")
    exit()

# Process files
for file_name in os.listdir(SOURCE_FOLDER):

    file_path = os.path.join(SOURCE_FOLDER, file_name)

    # Skip if not an image
    if not os.path.isfile(file_path):
        continue

    extension = os.path.splitext(file_name)[1].lower()

    if extension not in IMAGE_EXTENSIONS:
        continue

    # Decide category
    category_found = "Others"

    lower_name = file_name.lower()

    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in lower_name:
                category_found = category
                break

    # Create new filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    new_file_name = f"{category_found}_{timestamp}{extension}"

    destination_path = os.path.join(category_found, new_file_name)

    # Avoid duplicate names
    counter = 1
    while os.path.exists(destination_path):
        new_file_name = f"{category_found}_{timestamp}_{counter}{extension}"
        destination_path = os.path.join(category_found, new_file_name)
        counter += 1

    # Move and rename file
    shutil.move(file_path, destination_path)

    print(f"Moved: {file_name} → {destination_path}")

print("\nAll screenshots organized successfully!")
