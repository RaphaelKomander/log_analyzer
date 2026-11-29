import os


def scaffold_project(project_name: str = "pcap_log_analyzer") -> None:
    """Creates the dedicated project directory, subfolders, and empty .py files."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.join(base_dir, project_name)

    # 1. Define subdirectories relative to project_root
    subfolders = [
        "analyzer",
        "raw_logs",
        "output",
    ]

    # 2. Define files relative to project_root
    files = [
        "main.py",
        "generate_mock_logs.py",
        os.path.join("analyzer", "__init__.py"),
        os.path.join("analyzer", "exceptions.py"),
        os.path.join("analyzer", "models.py"),
        os.path.join("analyzer", "decorators.py"),
        os.path.join("analyzer", "engine.py"),
    ]

    # Create directories safely (exist_ok=True prevents FileExistsError)
    for folder in subfolders:
        target_folder = os.path.join(project_root, folder)
        os.makedirs(target_folder, exist_ok=True)
        print(f"📁 Verified directory: {target_folder}")

    # Create empty files without overwriting existing work
    for rel_path in files:
        target_file = os.path.join(project_root, rel_path)
        if not os.path.exists(target_file):
            with open(target_file, mode="w", encoding="utf-8") as f:
                pass  # Creates an empty 0-byte file
            print(f"📄 Created file:       {target_file}")
        else:
            print(f"⏭️  Skipped (exists):   {target_file}")


if __name__ == "__main__":
    scaffold_project()
