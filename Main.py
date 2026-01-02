from pathlib import Path
import shutil

EXTENSION_MAP = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Audio": [".mp3", ".wav", ".ogg"],
    "Documents": [".pdf", ".txt", ".docx"],
    "Archives": [".zip", ".rar", ".7z"],
}

def get_destination(file_path, base_folder):
    ext = file_path.suffix.lower()
    for folder_name, extensions in EXTENSION_MAP.items():
        if ext in extensions:
            return base_folder / folder_name
    return base_folder / "Other"

def main():
    folder_input = input("Enter folder path to organise: ").strip().strip('"')
    base_folder = Path(folder_input)

    if not base_folder.exists():
        print("That path does not exist.")
        return

    if not base_folder.is_dir():
        print("That path is not a folder.")
        return

    files = [p for p in base_folder.iterdir() if p.is_file()]

    if not files:
        print("No files to organise.")
        return

    moved = 0

    for file_path in files:
        dest_folder = get_destination(file_path, base_folder)
        dest_folder.mkdir(exist_ok=True)

        destination = dest_folder / file_path.name
        shutil.move(str(file_path), str(destination))
        moved += 1

        print(f"Moved: {file_path.name} → {dest_folder.name}/")

    print(f"\nDone. Moved {moved} files.")

# ===========================
#           Run
# ===========================
if __name__ == "__main__":
    main()