from pathlib import Path
from dataclasses import dataclass


@dataclass
class FileContent:
    path: str
    content: str
    size_bytes: int


class FileReader:

    def __init__(
        self,
        max_file_size_mb: int = 5
    ):
        self.max_file_size = (
            max_file_size_mb * 1024 * 1024
        )

    def read(
        self,
        file_path: str
    ) -> FileContent:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"File not found: {file_path}"
            )

        if not path.is_file():
            raise ValueError(
                f"Not a file: {file_path}"
            )

        file_size = path.stat().st_size

        if file_size > self.max_file_size:
            raise ValueError(
                f"File exceeds size limit: {file_path}"
            )

        content = path.read_text(
            encoding="utf-8",
            errors="ignore"
        )

        return FileContent(
            path=str(path),
            content=content,
            size_bytes=file_size
        )