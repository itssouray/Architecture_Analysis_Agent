import ast

from src.llm.openai_client import llm

from src.state.architecture_review_state import (
    InvestigationTask
)

from src.agents.planner.prompts import (
    PLANNER_PROMPT
)


class Planner:

    def create_plan(
        self,
        repository_summary: str
    ) -> list[InvestigationTask]:

        response = llm.invoke(
            [
                (
                    "system",
                    PLANNER_PROMPT
                ),
                (
                    "user",
                    repository_summary
                )
            ]
        )

        task_descriptions = ast.literal_eval(
            response.content
        )

        tasks = []

        for idx, description in enumerate(
            task_descriptions,
            start=1
        ):

            tasks.append(
                InvestigationTask(
                    id=idx,
                    description=description
                )
            )

        return tasks