import os
import shutil
from File_Editor.create_sum_report import update_sum_report


# Function to create a folder if it doesn't exist
def create_folder(folder_path):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"{folder_path} folder was created.")
        update_sum_report("Outputs/sum_report.txt", f"> {folder_path} folder was created.")

    else:
        print(f"{folder_path} already exists.")


# Function to move a file to a specified folder
def move_file(file_path, target_folder):
    # Ensure the target folder exists
    create_folder(target_folder)

    # Create the new file path
    new_file_path = os.path.join(target_folder, os.path.basename(file_path))

    # Move the file
    shutil.move(file_path, new_file_path)
    print(f"{file_path} has been moved to {new_file_path}.")
    update_sum_report("Outputs/sum_report.txt", f"> {file_path} has been moved to {new_file_path}.")
