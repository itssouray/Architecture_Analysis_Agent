from collections import Counter

from src.llm.openai_client import llm

from src.report.prompts import (
    REPORT_PROMPT
)

from src.state.architecture_review_state import (
    ArchitectureReviewState
)


class ReportGenerator:

    def generate(
        self,
        state: ArchitectureReviewState
    ) -> str:

        top_symbols = [
            (
                symbol.symbol_type,
                symbol.name,
                symbol.file_path
            )
            for symbol in state.symbols[:50]
        ]

        internal_dependencies = [
            dependency.imported_module
            for dependency in state.dependencies
            if dependency.internal
        ]

        dependency_counts = Counter(
            internal_dependencies
        )

        evidence = f"""
Repository Summary

Total Directories:
{state.repository_structure.total_directories}

Total Files:
{state.repository_structure.total_files}

File Extensions:
{state.repository_structure.file_extensions}

Directories:
{state.repository_structure.directories}


Symbol Summary

Total Symbols:
{len(state.symbols)}

Sample Symbols:
{top_symbols}


Dependency Summary

Total Dependencies:
{len(state.dependencies)}

Internal Dependencies:
{dependency_counts.most_common(30)}


Reflection Notes

{state.reflection_notes}
"""

        response = llm.invoke(
            [
                (
                    "system",
                    REPORT_PROMPT
                ),
                (
                    "user",
                    evidence
                )
            ]
        )

        state.final_report = (
            response.content
        )

        return state.final_report