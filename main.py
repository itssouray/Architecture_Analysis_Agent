from src.orchestration.workflow import (
    ArchitectureReviewWorkflow
)


def main():

    workflow = (
        ArchitectureReviewWorkflow()
    )

    state = workflow.run(
        "/home/sourav/Program/backup-sourav/programe/AI/Agents/Architecture_Review_Agent"
    )

    print(
        "\n" + "=" * 80
    )

    print(
        state.final_report
    )


if __name__ == "__main__":
    main()