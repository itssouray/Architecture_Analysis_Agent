from pathlib import Path
from collections import Counter
from dataclasses import dataclass


@dataclass
class RepositoryStructure:
    root: str
    directories: list[str]
    files: list[str]

    total_directories: int
    total_files: int

    file_extensions: dict[str, int]


class RepositoryScanner:

    IGNORE_DIRS = {
        ".git",
        "node_modules",
        "__pycache__",
        "venv",
        ".venv",
        "dist",
        "build",
        ".pytest_cache",
        ".mypy_cache"
    }

    def scan(
        self,
        repository_path: str
    ) -> RepositoryStructure:

        root = Path(repository_path)

        if not root.exists():
            raise FileNotFoundError(
                f"Repository not found: {repository_path}"
            )

        if not root.is_dir():
            raise ValueError(
                f"{repository_path} is not a directory"
            )

        directories = []
        files = []

        extension_counter = Counter()

        for item in root.rglob("*"):

            if any(
                ignored in item.parts
                for ignored in self.IGNORE_DIRS
            ):
                continue

            relative_path = str(
                item.relative_to(root)
            )

            if item.is_dir():
                directories.append(relative_path)

            elif item.is_file():

                files.append(relative_path)

                suffix = item.suffix.lower()

                if suffix:
                    extension_counter[suffix] += 1
                else:
                    extension_counter["NO_EXTENSION"] += 1

        return RepositoryStructure(
            root=str(root.resolve()),
            directories=sorted(directories),
            files=sorted(files),
            total_directories=len(directories),
            total_files=len(files),
            file_extensions=dict(
                sorted(extension_counter.items())
            )
        )