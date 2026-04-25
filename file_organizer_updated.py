import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

# File categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Documents": [".pdf", ".docx", ".doc", ".pptx", ".xlsx", ".csv"],
    "TextFiles": [".txt", ".md", ".log", ".rtf"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".php"]
}

# Function to select folder
def browse_folder():
    folder = filedialog.askdirectory()
    if folder:
        folder_path.set(folder)

def organize_files():
    source_folder = folder_path.get()

    if not source_folder:
        messagebox.showerror("Error", "Please select a folder first!")
        return

    try:
        for file in os.listdir(source_folder):
            file_path = os.path.join(source_folder, file)

            if os.path.isdir(file_path):
                continue

            _, extension = os.path.splitext(file)
            extension = extension.lower()

            moved = False

            for folder_name, extensions in file_types.items():
                if extension in extensions:
                    destination_folder = os.path.join(source_folder, folder_name)

                    if not os.path.exists(destination_folder):
                        os.makedirs(destination_folder)

                    shutil.move(file_path, os.path.join(destination_folder, file))
                    output_box.insert(tk.END, f"Moved {file} -> {folder_name}\n")
                    moved = True
                    break

            if not moved:
                destination_folder = os.path.join(source_folder, "Others")

                if not os.path.exists(destination_folder):
                    os.makedirs(destination_folder)

                shutil.move(file_path, os.path.join(destination_folder, file))
                output_box.insert(tk.END, f"Moved {file} -> Others\n")

        messagebox.showinfo("Success", "Files organized successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# Tkinter UI
root = tk.Tk()
root.title("File Organizer")
root.geometry("500x400")

folder_path = tk.StringVar()

# Main Label
tk.Label(root, text="Select Folder:", font=("Arial", 12)).pack(pady=5)

# Folder Selection
tk.Entry(root, textvariable=folder_path, width=50).pack(pady=5)

# Browse folders
tk.Button(root, text="Browse", command=browse_folder).pack(pady=5)

# Organize files
tk.Button(root, text="Organize Files", command=organize_files, bg="green", fg="white").pack(pady=10)

# Output box
output_box = tk.Text(root, height=12, width=60)
output_box.pack(pady=10)

root.mainloop()