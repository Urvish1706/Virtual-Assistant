import os
from pathlib import Path

def find_file(filename):
    if not filename.strip():
        return "Please enter a filename."

    home = Path.home()

    folders = [
        home / "Desktop",
        home / "Documents",
        home / "Downloads",
        home / "OneDrive"
    ]

    results = []

    for folder in folders:
        if not folder.exists():
            continue

        for root, dirs, files in os.walk(folder):
            dirs[:] = [
                d for d in dirs
                if d not in (
                    "venv", ".venv", ".git",
                    "node_modules", "__pycache__"
                )
            ]

            for file in files:
                if filename.lower() in file.lower():
                    results.append(os.path.join(root, file))

                    if len(results) >= 10:
                        return "\n\n".join(results)

    if results:
        return "\n\n".join(results)

    return "File not found."