from src.orchestration.workflow import (
    ArchitectureReviewWorkflow
)


def main():

    workflow = (
        ArchitectureReviewWorkflow()
    )

    state = workflow.run(
        "your/repo/path"
    )

    print(
        "\n" + "=" * 80
    )

    print(
        state.final_report
    )


if __name__ == "__main__":
    main()