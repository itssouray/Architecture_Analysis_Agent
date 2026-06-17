import ast
from pathlib import Path
from dataclasses import dataclass

from src.tools.file_reader import FileReader


@dataclass
class Dependency:
    source_file: str
    imported_module: str
    line_number: int
    internal: bool


class DependencyAnalyzer:

    IGNORE_DIRS = {
        ".git",
        ".venv",
        "venv",
        "__pycache__",
        "node_modules",
        "dist",
        "build",
        ".pytest_cache",
        ".mypy_cache"
    }

    def __init__(self):
        self.file_reader = FileReader()

    def analyze(
        self,
        repository_path: str
    ) -> list[Dependency]:

        repository = Path(repository_path)

        if not repository.exists():
            raise FileNotFoundError(
                f"Repository not found: {repository_path}"
            )

        dependencies = []

        for python_file in repository.rglob("*.py"):

            if any(
                ignored in python_file.parts
                for ignored in self.IGNORE_DIRS
            ):
                continue

            dependencies.extend(
                self._extract_dependencies(
                    str(python_file)
                )
            )

        return dependencies

    def _extract_dependencies(
        self,
        file_path: str
    ) -> list[Dependency]:

        dependencies = []

        try:

            file_content = self.file_reader.read(
                file_path
            )

            tree = ast.parse(
                file_content.content
            )

            for node in ast.walk(tree):

                if isinstance(
                    node,
                    ast.Import
                ):

                    for alias in node.names:

                        module_name = alias.name

                        dependencies.append(
                            Dependency(
                                source_file=file_path,
                                imported_module=module_name,
                                line_number=node.lineno,
                                internal=module_name.startswith(
                                    "src."
                                )
                            )
                        )

                elif isinstance(
                    node,
                    ast.ImportFrom
                ):

                    module_name = (
                        node.module
                        if node.module
                        else "relative_import"
                    )

                    dependencies.append(
                        Dependency(
                            source_file=file_path,
                            imported_module=module_name,
                            line_number=node.lineno,
                            internal=module_name.startswith(
                                "src."
                            )
                        )
                    )

        except Exception as e:
            print(
                f"Failed to analyze {file_path}: {e}"
            )

        return dependencies