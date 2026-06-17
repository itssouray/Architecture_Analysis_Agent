import ast

from src.llm.openai_client import llm

from src.agents.replanner.prompts import (
    REPLANNER_PROMPT
)

from src.state.architecture_review_state import (
    ArchitectureReviewState,
    InvestigationTask
)


class Replanner:

    def replan(
        self,
        state: ArchitectureReviewState
    ) -> list[InvestigationTask]:

        context = f"""
Available Investigation Capabilities:

1. Repository Structure Analysis
   - Directories
   - Files
   - File Extensions

2. Symbol Analysis
   - Classes
   - Functions
   - Modules

3. Dependency Analysis
   - Internal Dependencies
   - External Dependencies
   - Import Relationships

Completed Tasks:
{state.completed_tasks}

Reflection Notes:
{state.reflection_notes}

Rules:

- Generate follow-up tasks ONLY if they can be completed
  using the available capabilities.

- Do NOT generate tasks involving:
  - Runtime Behavior
  - Method Call Graphs
  - Class Hierarchies
  - Data Flow Analysis
  - Communication Protocols
  - Testing
  - CI/CD
  - Deployment
  - Security Audits
  - Infrastructure
  - Database Analysis
  - Architectural Diagrams

- If sufficient information has already been collected,
  return an empty list.
"""
        response = llm.invoke(
            [
                (
                    "system",
                    REPLANNER_PROMPT
                ),
                (
                    "user",
                    context
                )
            ]
        )

        task_descriptions = ast.literal_eval(
            response.content
        )

        existing_tasks = {
            task.lower()
            for task in state.completed_tasks
        }

        filtered_descriptions = [
            task
            for task in task_descriptions
            if task.lower() not in existing_tasks
        ]

        if not filtered_descriptions:
            return []

        tasks = []

        for idx, description in enumerate(
            filtered_descriptions,
            start=1
        ):
            tasks.append(
                InvestigationTask(
                    id=idx,
                    description=description
                )
            )

        return tasks