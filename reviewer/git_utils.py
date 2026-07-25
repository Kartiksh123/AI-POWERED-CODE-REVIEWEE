import subprocess

def get_diff():
    diff = subprocess.check_output(
        ["git", "show"],
        text=True
    )
    return diff