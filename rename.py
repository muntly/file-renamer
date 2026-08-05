import os
from pathlib import Path


print("Hello File Renamer!")

def name_files_from_path(path_name = None):
    folder = Path(path_name)
    file_names = os.listdir(folder)
    for file in file_names:
        print(file)


name_files_from_path()