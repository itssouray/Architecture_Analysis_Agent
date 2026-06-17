from dataclasses import dataclass, field

from src.tools.repository_scanner import (
    RepositoryStructure
)

from src.tools.symbol_search import (
    Symbol
)

from src.tools.dependency_analyzer import (
    Dependency
)


@dataclass
class InvestigationTask:
    id: int
    description: str
    completed: bool = False


@dataclass
class Finding:
    title: str
    description: str
    evidence: list[str] = field(
        default_factory=list
    )


@dataclass
class Risk:
    title: str
    description: str
    severity: str


@dataclass
class Recommendation:
    title: str
    description: str

@dataclass
class Evidence:
    task_id: int
    source: str
    content: str


@dataclass
class ArchitectureReviewState:

    repository_path: str

    repository_structure: (
        RepositoryStructure | None
    ) = None

    symbols: list[Symbol] = field(
        default_factory=list
    )

    architecture_evidence: list[Evidence] = field(
        default_factory=list
    )   

    dependencies: list[Dependency] = field(
        default_factory=list
    )

    plan: list[InvestigationTask] = field(
        default_factory=list
    )

    completed_tasks: list[str] = field(
        default_factory=list
    )

    findings: list[Finding] = field(
        default_factory=list
    )

    risks: list[Risk] = field(
        default_factory=list
    )

    recommendations: list[
        Recommendation
    ] = field(
        default_factory=list
    )

    reflection_notes: list[str] = field(
        default_factory=list
    )

    final_report: str = ""