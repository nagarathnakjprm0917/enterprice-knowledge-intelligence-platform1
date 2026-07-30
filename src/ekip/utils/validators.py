from pathlib import Path

from ekip.config.constants import SUPPORTED_EXTENSIONS
from ekip.exceptions.custom_exception import EKIPException


def validate_file(file_path: str) -> bool:
    """
    Validate uploaded document.

    Checks:
    - File exists
    - File extension
    - File is not empty
    """

    path = Path(file_path)

    # Check file exists
    if not path.exists():
        raise EKIPException(f"File not found: {file_path}")

    # Check extension
    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise EKIPException(
            f"Unsupported file type: {path.suffix}"
        )

    # Check empty file
    if path.stat().st_size == 0:
        raise EKIPException(
            "Uploaded file is empty."
        )

    return True