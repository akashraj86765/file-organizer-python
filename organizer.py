from pathlib import Path
import shutil

# 1. We create a "dictionary" to map file extensions to folder names.
# Think of it like a phonebook: "When you see .jpg, put it in Images."
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Programs": [".py", ".c", ".java", ".kt", ".html", ".css", ".js"],
}

# 2. This function figures out which folder a file belongs to based on its extension.
def get_category(file_extension):
    # We convert the extension to lowercase so .JPG and .jpg are treated the same.
    ext = file_extension.lower()
    
    # We loop through our CATEGORIES dictionary to find a match.
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
            
    # If the extension isn't in our dictionary, put it in "Others".
    return "Others"

# 3. This is the main function that does the organizing.
def organize_folder(folder_path):
    folder = Path(folder_path)

    # Check if the folder actually exists.
    if not folder.exists():
        print("❌ Error: Folder does not exist.")
        return

    print(f"📂 Organizing folder: {folder_path}...")

    # Loop through every single item in the folder.
    for item in folder.iterdir():
        # We only want to move files, not other folders.
        if item.is_file():
            # Get the file extension (like '.txt')
            extension = item.suffix
            
            # Skip files with no extension
            if not extension:
                continue

            # Find out where this file should go.
            category = get_category(extension)
            
            # Create the target folder (e.g., Images, Documents) if it doesn't exist yet.
            target_folder = folder / category
            target_folder.mkdir(exist_ok=True)

            # Create the full path for where the file will move.
            target_path = target_folder / item.name

            # Move the file!
            shutil.move(str(item), str(target_path))
            print(f"✅ Moved: {item.name} -> {category}/")

    print("🎉 Done organizing!")

# 4. This is the starting point of our program.
if __name__ == "__main__":
    print("--- Python File Organizer ---")
    # Ask the user for the folder path.
    path_input = input("Enter the folder path to organize: ").strip()
    
    # Run the function.
    organize_folder(path_input)