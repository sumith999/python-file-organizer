import os
import shutil

def main():
    # Ask user for the folder path
    folder = input("Enter folder path to organize: ").strip()

    # Check if folder exists
    if not os.path.exists(folder):
        print("Folder not found.")
        return

    # File type categories
    file_types = {
        "Images": (".jpg", ".png", ".jpeg", ".gif"),
        "Documents": (".pdf", ".docx", ".txt"),
        "Videos": (".mp4", ".mkv"),
        "Music": (".mp3", ".wav"),
        "Code": (".py", ".java", ".js")
    }

    # Loop through all items inside the folder
    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)

        # Skip folders
        if not os.path.isfile(file_path):
            continue

        moved = False

        # Check file category
        for category, extensions in file_types.items():
            if file.lower().endswith(extensions):

                category_folder = os.path.join(folder, category)

                # Create category folder if not exists
                os.makedirs(category_folder, exist_ok=True)

                # Move file
                shutil.move(file_path, category_folder)
                moved = True
                break

        # If file type did not match any category
        if not moved:
            others = os.path.join(folder, "Others")
            os.makedirs(others, exist_ok=True)
            shutil.move(file_path, others)

    print("Files have been successfully organized!")


if __name__ == "__main__":
    main()
