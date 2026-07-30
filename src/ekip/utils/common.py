from pathlib import Path
from datetime import datetime


def ensure_directory(path: str) -> Path:
    """
    Create a directory if it does not exist.

    Parameters
    ----------
    path : str
        Directory path.

    Returns
    -------
    Path
        Path object.
    """

    directory = Path(path)

    directory.mkdir(parents=True, exist_ok=True)

    return directory


def generate_timestamp() -> str:
    """
    Generate current timestamp.

    Returns
    -------
    str
        Timestamp in YYYYMMDD_HHMMSS format.
    """

    return datetime.now().strftime("%Y%m%d_%H%M%S")


def get_file_size(file_path: str) -> float:
    """
    Return file size in MB.

    Parameters
    ----------
    file_path : str

    Returns
    -------
    float
    """

    path = Path(file_path)

    return round(path.stat().st_size / (1024 * 1024), 2)