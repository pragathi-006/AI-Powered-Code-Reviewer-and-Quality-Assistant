import os


def get_python_files(folder_path):
    """
    Return full paths of all Python files inside a folder.
    """

    python_files = []

    for file in os.listdir(folder_path):

        if file.endswith(".py"):

            full_path = os.path.join(folder_path, file)

            python_files.append(full_path)

    return sorted(python_files)