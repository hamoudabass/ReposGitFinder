from pathlib import Path
import os
import subprocess

# Find path for Desktop according for different os

home = Path.home()

possible = ["Desktop","Bureau"]

for name in possible:
    path = home / name
    if path.exists():
        DESKTOP_PATH = path
        break

# Verifie si c'est un dossier dossier git
def is_git_repo(path):
    return os.path.isdir(os.path.join(path, ".git"))

# Verifie les status de chaque fichier dans ce dossier git
def get_git_status(path):
    try:
        result = subprocess.run(
            ["git", "-C", path, "status", "--short"],
            capture_output=True,
            text=True
        )
        return result.stdout.strip() or "✔ Clean repo"
    except Exception as e:
        return f"Error: {e}"

# Cette fonction permet de scanner le Bureau et inclus les fonctions: is_git_repo & get_git_status
def scan_desktop_projects():
    print(f"Scanning: {DESKTOP_PATH}\n")

    for item in os.listdir(DESKTOP_PATH):
        full_path = os.path.join(DESKTOP_PATH, item)

        if os.path.isdir(full_path) and is_git_repo(full_path):
            print(f"📁 {item}")
            print(get_git_status(full_path))
            print("-" * 40)

if __name__ == "__main__":
    scan_desktop_projects()