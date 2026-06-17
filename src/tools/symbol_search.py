import ast
from pathlib import Path
from dataclasses import dataclass

from src.tools.file_reader import FileReader


@dataclass
class Symbol:
    name: str
    symbol_type: str
    file_path: str
    line_number: int


class SymbolSearch:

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

    SKIP_FUNCTIONS = {
        "__init__",
        "__str__",
        "__repr__",
        "__enter__",
        "__exit__",
        "__del__"
    }

    def __init__(self):
        self.file_reader = FileReader()

    def find_symbols(
        self,
        repository_path: str
    ) -> list[Symbol]:

        repository = Path(repository_path)

        if not repository.exists():
            raise FileNotFoundError(
                f"Repository not found: {repository_path}"
            )

        symbols = []

        for python_file in repository.rglob("*.py"):

            if any(
                ignored in python_file.parts
                for ignored in self.IGNORE_DIRS
            ):
                continue

            symbols.extend(
                self._extract_python_symbols(
                    str(python_file)
                )
            )

        return symbols

    def _extract_python_symbols(
        self,
        file_path: str
    ) -> list[Symbol]:

        symbols = []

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
                    ast.ClassDef
                ):
                    symbols.append(
                        Symbol(
                            name=node.name,
                            symbol_type="class",
                            file_path=file_path,
                            line_number=node.lineno
                        )
                    )

                elif isinstance(
                    node,
                    ast.FunctionDef
                ):

                    if node.name in self.SKIP_FUNCTIONS:
                        continue

                    symbols.append(
                        Symbol(
                            name=node.name,
                            symbol_type="function",
                            file_path=file_path,
                            line_number=node.lineno
                        )
                    )

                elif isinstance(
                    node,
                    ast.AsyncFunctionDef
                ):

                    if node.name in self.SKIP_FUNCTIONS:
                        continue

                    symbols.append(
                        Symbol(
                            name=node.name,
                            symbol_type="async_function",
                            file_path=file_path,
                            line_number=node.lineno
                        )
                    )

        except Exception as e:
            print(
                f"Failed to analyze {file_path}: {e}"
            )

        return symbols