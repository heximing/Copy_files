import os
import time
import shutil


def find_file_os_walk(start_dir, filename_to_find):
    found_files = []
    for dirpath, _, filenames in os.walk(start_dir):
        for filename in filenames:
            if filename_to_find.lower() == filename.lower():
                found_files.append(os.path.join(dirpath, filename))
    return found_files


def copy_and_rename_if_exists(source_path, destination_dir):
    """
    Copies a file to a destination directory, renaming it if a file with the same name already exists.

    Args:
        source_path (str): The path to the source file.
        destination_dir (str): The path to the destination directory.
    """
    # Ensure the destination directory exists
    os.makedirs(destination_dir, exist_ok=True)

    # Extract filename and extension
    filename = os.path.basename(source_path)
    base_name, extension = os.path.splitext(filename)

    # Construct the initial destination path
    destination_path = os.path.join(destination_dir, filename)

    # Check if the file already exists and generate a new name if necessary
    counter = 1
    while os.path.exists(destination_path):
        new_filename = "{}_{}{}".format(base_name, counter, extension)
        destination_path = os.path.join(destination_dir, new_filename)
        counter += 1

    # Copy the file with metadata
    try:
        shutil.copy2(source_path, destination_path)
        print("copied to '{}'".format(destination_path), end='; ')
    except Exception as e:
        print("Error copying file: {}".format(e), end='; ')


if __name__ == '__main__':
    _from_dir = os.path.join(os.path.sep, 'D', 'Media', 'Paris_Wedding')
    _to_dir = os.path.join(os.path.sep, 'D', 'Media', 'Paris_Wedding', 'Sam_pick')
    os.makedirs(_to_dir, exist_ok=True)

    _current_file_dir = os.path.dirname(os.path.abspath(__file__))
    _read_file_names = os.path.join(_current_file_dir, 'file_names.txt')

    _from_names = []
    _ext = '.jpg'

    with open(_read_file_names, 'r') as _file:
        _lines = _file.readlines()
        for _line in _lines:
            _from_names.append(_line.strip() + _ext)  # .strip() removes newline characters

    for _name in _from_names:
        _start_time = time.perf_counter()
        found_paths = find_file_os_walk(start_dir=_from_dir, filename_to_find=_name)
        if found_paths:
            for _found in found_paths:
                if _found.lower() != os.path.join(_to_dir, _name).lower():
                    print("Found '{}' at '{}'".format(_name, _found), end='; ')
                    copy_and_rename_if_exists(_found, _to_dir)
        else:
            print("'{}' not found.".format(_name), end='; ')
        print("takes time = {}s".format(time.perf_counter() - _start_time))
