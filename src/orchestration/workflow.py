from src.state.architecture_review_state import (
    ArchitectureReviewState
)

from src.agents.planner.planner import (
    Planner
)

from src.agents.executor.executor import (
    Executor
)

from src.agents.reflector.reflector import (
    Reflector
)

from src.agents.replanner.replanner import (
    Replanner
)

from src.report.report_generator import (
    ReportGenerator
)


class ArchitectureReviewWorkflow:

    MAX_REPLANNING_CYCLES = 1

    def __init__(self):

        self.planner = Planner()

        self.executor = Executor()

        self.reflector = Reflector()

        self.replanner = Replanner()

        self.report_generator = (ReportGenerator())

    def _build_repository_summary(
        self,
        state: ArchitectureReviewState
    ) -> str:

        structure = state.repository_structure

        return f"""
Repository Path:
{state.repository_path}

Total Directories:
{structure.total_directories}

Total Files:
{structure.total_files}

File Extensions:
{structure.file_extensions}

Directories:
{structure.directories}
"""

    def run(
        self,
        repository_path: str
    ) -> ArchitectureReviewState:

        state = ArchitectureReviewState(
            repository_path=repository_path
        )

        print("\n[1/5] Scanning Repository...")

        state.repository_structure = (
            self.executor.repository_scanner.scan(
                repository_path
            )
        )

        print(
            f"Found {state.repository_structure.total_files} files"
        )

        print("\n[2/5] Creating Investigation Plan...")

        repository_summary = (
            self._build_repository_summary(
                state
            )
        )

        state.plan = (
            self.planner.create_plan(
                repository_summary
            )
        )

        print(
            f"Generated {len(state.plan)} tasks"
        )

        print("\n[3/5] Executing Plan...")

        for task in state.plan:

            print(
                f"Executing: {task.description}"
            )

            state = self.executor.execute_task(
                task,
                state
            )

        print("\n[4/5] Reflecting...")

        state = self.reflector.reflect(
            state
        )

        for cycle in range(
            self.MAX_REPLANNING_CYCLES
        ):

            print(
                f"\nReplanning Cycle {cycle + 1}"
            )

            new_tasks = (
                self.replanner.replan(
                    state
                )
            )

            if not new_tasks:

                print(
                    "No additional investigation required."
                )

                break

            print(
                f"Generated {len(new_tasks)} new tasks"
            )

            state.plan.extend(
                new_tasks
            )

            for task in new_tasks:

                print(
                    f"Executing: {task.description}"
                )

                state = (
                    self.executor.execute_task(
                        task,
                        state
                    )
                )

            state = self.reflector.reflect(
                state
            )

        print(
            "\n[5/5] Investigation Complete"
        )

        print(
            "\nGenerating Architecture Review Report..."
        )

        state.final_report = (
            self.report_generator.generate(
                state
            )
        )

        print("\nArchitecture Review Complete!")

        return state