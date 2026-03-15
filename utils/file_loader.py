import os
import json

def load_python_files(folder_path="examples"):
    return sorted(
        f for f in os.listdir(folder_path)
        if f.endswith(".py")
    )

def read_file(folder_path, filename):
    with open(os.path.join(folder_path, filename), "r", encoding="utf-8") as f:
        return f.read()

def save_json_report(output_path, report):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)