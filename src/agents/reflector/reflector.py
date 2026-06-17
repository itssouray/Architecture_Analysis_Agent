import ast

from src.llm.openai_client import llm

from src.agents.reflector.prompts import (
    REFLECTOR_PROMPT
)

from src.state.architecture_review_state import (
    ArchitectureReviewState
)


class Reflector:

    def reflect(
        self,
        state: ArchitectureReviewState
    ) -> ArchitectureReviewState:

        summary = f"""
Repository Structure:
{state.repository_structure}

Total Symbols:
{len(state.symbols)}

Total Dependencies:
{len(state.dependencies)}
"""

        response = llm.invoke(
            [
                (
                    "system",
                    REFLECTOR_PROMPT
                ),
                (
                    "user",
                    summary
                )
            ]
        )

        notes = ast.literal_eval(
            response.content
        )

        state.reflection_notes = notes

        return state