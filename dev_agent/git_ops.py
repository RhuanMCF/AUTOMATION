# git_ops.py

import subprocess

def run(cmd):
    subprocess.run(cmd, check=True)

def git_has_changes():
    result = subprocess.run(
        ["git", "status", "--porcelain"],
        capture_output=True,
        text=True
    )
    return bool(result.stdout.strip())

def git_commit_and_push(message):
    run(["git", "add", "."])
    run(["git", "commit", "-m", message])
    # run(["git", "push"])  # Removido para teste local
