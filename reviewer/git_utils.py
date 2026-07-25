import subprocess


def get_diff():
    try:
        diff = subprocess.check_output(
            ["git", "show"],
            text=True,
            stderr=subprocess.STDOUT
        )
        return diff

    except subprocess.CalledProcessError:
        return "Error: This folder is not a Git repository."