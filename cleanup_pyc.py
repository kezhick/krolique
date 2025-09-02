import os

def cleanup_pyc_files(directory):
    """
    Recursively finds and removes all .pyc files in a directory.
    """
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(".pyc"):
                file_path = os.path.join(root, file)
                try:
                    os.remove(file_path)
                    print(f"Removed: {file_path}")
                except OSError as e:
                    print(f"Error removing {file_path}: {e}")

if __name__ == "__main__":
    project_directory = "dark_fantasy_game"
    print(f"Cleaning .pyc files in '{project_directory}'...")
    cleanup_pyc_files(project_directory)
    print("Cleanup complete.")