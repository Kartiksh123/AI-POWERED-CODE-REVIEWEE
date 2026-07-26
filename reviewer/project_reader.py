import zipfile
import tempfile
from pathlib import Path

SUPPORTED_EXTENSIONS = {
    ".py",
    ".cpp",
    ".c",
    ".java",
    ".js",
    ".ts",
    ".go",
    ".cs"
}


def read_zip(zip_file):

    combined = ""

    with tempfile.TemporaryDirectory() as temp:

        with zipfile.ZipFile(zip_file) as z:

            z.extractall(temp)

        for file in Path(temp).rglob("*"):

            if file.suffix.lower() in SUPPORTED_EXTENSIONS:

                try:

                    code = file.read_text(
                        encoding="utf-8",
                        errors="ignore"
                    )

                    combined += f"""

===========================
File:
{file.name}
===========================

{code}

"""

                except:

                    pass

    return combined