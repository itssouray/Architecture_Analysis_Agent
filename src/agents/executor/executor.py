from src.tools.repository_scanner import (
    RepositoryScanner
)

from src.tools.symbol_search import (
    SymbolSearch
)

from src.tools.dependency_analyzer import (
    DependencyAnalyzer
)

from src.state.architecture_review_state import (
    ArchitectureReviewState,
    InvestigationTask
)


class Executor:

    def __init__(self):

        self.repository_scanner = (
            RepositoryScanner()
        )

        self.symbol_search = (
            SymbolSearch()
        )

        self.dependency_analyzer = (
            DependencyAnalyzer()
        )

    def execute_task(
        self,
        task: InvestigationTask,
        state: ArchitectureReviewState
    ) -> ArchitectureReviewState:

        task_name = (
            task.description.lower()
        )

        if "structure" in task_name:

            state.repository_structure = (
                self.repository_scanner.scan(
                    state.repository_path
                )
            )

        elif "module" in task_name:

            state.symbols = (
                self.symbol_search.find_symbols(
                    state.repository_path
                )
            )

        elif "dependency" in task_name:

            state.dependencies = (
                self.dependency_analyzer.analyze(
                    state.repository_path
                )
            )

        task.completed = True

        state.completed_tasks.append(
            task.description
        )

        return state