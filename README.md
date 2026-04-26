Automated File Organizer

## Overview

This is a Python script that automatically organizes cluttered folders by sorting files into categorized subfolders based on their extensions.

It scans a specified directory, identifies file types, and categorizes them into predefined folders such as Images, Videos, Audio, Archives, Documents, TextFiles, and Code. Any unrecognized formats are safely moved into an "Others" folder.

This lightweight tool is easy to use and helps maintain a clean file system without manual sorting.

---

## Features

* Automatic file categorization based on extensions
* 8 predefined categories (Images, Videos, Audio, Archives, Documents, TextFiles, Code, Others)
* Automatically creates destination folders if they do not exist
* Lightweight and fast execution

---

## Technologies Used

* Python (Built-in `os` and `shutil` modules)

---

## Project Structure

* organizer.py → main sorting script (rename as needed)

---

## Note

Before running this script on important directories, it is highly recommended to test it on a sample folder to ensure files are organized exactly as you expect. You will need to manually edit the `source_folder` path inside the script before running it.

---

## ⚠️ Windows SmartScreen Warning

When running the `.exe`, Windows may show a SmartScreen warning.
This happens because the app is self-signed (no paid code certificate). It's safe to proceed.

**To bypass:**
1. Click **"More info"** on the warning dialog
2. Click **"Run anyway"**

Prefer to trust nothing? Run directly from source instead:
```bash
pip install -r requirements.txt
python file_organizer_updated.py
```
## Author

Saad Bin Arshad
