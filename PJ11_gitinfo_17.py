import os
from datetime import datetime

def get_git_commit_hash():
    try:
        return os.popen("git rev-parse HEAD").read().strip()
    except Exception:
        return "Git commit ЖОК"

def get_git_commit_date():
    try:
        return os.popen("git log -1 --format=%cd").read().strip()
    except Exception:
        return "Commit ЖОК"

def save_build_info():
    commit_hash = get_git_commit_hash()
    commit_date = get_git_commit_date()
    build_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("build_info.txt", "w", encoding="utf-8") as file:
        file.write(f"Commit hash: {commit_hash}\n")
        file.write(f"Commit date: {commit_date}\n")
        file.write(f"Build time: {build_time}\n")

    print(" build_info.txt файлы жасалды.")

if __name__ == "__main__":
    save_build_info()
