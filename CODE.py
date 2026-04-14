import os
import shutil

# Replace the placeholder path by pasting/typing your actual folder path
source_folder = r"path"

# Mapping of categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Documents": [".pdf", ".docx", ".doc", ".pptx", ".xlsx", ".csv"],
    "TextFiles": [".txt", ".md", ".log", ".rtf"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".php"]
}

# Loop through all items in the source folder
# 1) Gets each file and folder one by one
# 2) Skips directories (only processes files)
# 3) Extracts file extension for classification
# 4) Prepares file path for moving operation
for file in os.listdir(source_folder):
    file_path = os.path.join(source_folder, file)

    if os.path.isdir(file_path):
        continue

    _, extension = os.path.splitext(file)
    extension = extension.lower()

    moved = False


    # Check file extension against predefined categories
    # 1) Matches file type with correct folder category
    # 2) Creates category folder if it does not exist
    # 3) Moves file into the correct category folder
    # 4) Marks file as moved and stops further checking
    for folder_name, extensions in file_types.items():
        if extension in extensions:
            destination_folder = os.path.join(source_folder, folder_name)

            if not os.path.exists(destination_folder):
                os.makedirs(destination_folder)

            shutil.move(file_path, os.path.join(destination_folder, file))
            print(f"Moved {file} -> {folder_name}")
            moved = True
            break

    # This is for the files types that are not detected by this system
    if not moved:
        destination_folder = os.path.join(source_folder, "Others")

        if not os.path.exists(destination_folder):
            os.makedirs(destination_folder)

        shutil.move(file_path, os.path.join(destination_folder, file))
        print(f"Moved {file} -> Others")