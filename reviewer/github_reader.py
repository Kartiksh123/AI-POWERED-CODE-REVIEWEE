import shutil
import tempfile
from pathlib import Path

from git import Repo

SUPPORTED_EXTENSIONS = {
    ".py",
    ".cpp",
    ".c",
    ".java",
    ".js",
    ".ts",
    ".go",
    ".cs",
}

IGNORE_DIRS = {
    ".git",
    "venv",
    ".venv",
    "env",
    "__pycache__",
    "node_modules",
    "dist",
    "build",
    ".idea",
    ".vscode",
    "target",
    "bin",
    "obj",
}

MAX_FILE_SIZE = 100 * 1024      # 100 KB
MAX_TOTAL_SIZE = 200 * 1024     # 200 KB


def read_github_repo(repo_url):
    temp_dir = tempfile.mkdtemp()

    try:
        Repo.clone_from(repo_url, temp_dir)

        combined = ""
        total_size = 0
        reviewed_files = []

        for file in Path(temp_dir).rglob("*"):

            if not file.is_file():
                continue

            if any(part in IGNORE_DIRS for part in file.parts):
                continue

            if file.suffix.lower() not in SUPPORTED_EXTENSIONS:
                continue

            try:
                size = file.stat().st_size

                if size > MAX_FILE_SIZE:
                    continue

                if total_size + size > MAX_TOTAL_SIZE:
                    break

                code = file.read_text(
                    encoding="utf-8",
                    errors="ignore"
                )

                relative = file.relative_to(temp_dir)

                combined += f"""

=================================================
File: {relative}
=================================================

{code}

"""

                reviewed_files.append(str(relative))
                total_size += size

            except Exception:
                pass

        if not reviewed_files:
            raise Exception("No supported source files found.")

        return combined, reviewed_files

    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)