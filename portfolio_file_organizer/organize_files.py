import os
import shutil

TARGET_FOLDER = "sample_files"


def organize_files():
    for filename in os.listdir(TARGET_FOLDER):
        file_path = os.path.join(TARGET_FOLDER, filename)

        if os.path.isfile(file_path):
            name, ext = os.path.splitext(filename)
            ext = ext[1:].lower()

            if not ext:
                continue

            folder_path = os.path.join(TARGET_FOLDER, ext)

            if not os.path.exists(folder_path):
                os.makedirs(folder_path)

            new_name = name.replace(" ", "_").lower() + "." + ext
            new_path = os.path.join(folder_path, new_name)

            shutil.move(file_path, new_path)

    print("Files organized successfully!")


if __name__ == "__main__":
    organize_files()
