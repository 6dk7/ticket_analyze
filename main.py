from graph import build_graph
from models import AgentState


def main():
    app = build_graph()

    initial_state = AgentState(
        input_path="sample_tickets.csv",
        output_path="output.json"
    )

    final_state = app.invoke(initial_state)

    print("Pipeline finished.")
    print(f"Processed tickets: {len(final_state['analyzed_tickets'])}")

    if final_state["errors"]:
        print("Errors:")
        for error in final_state["errors"]:
            print(f"- {error}")
    else:
        print("Results saved to output.json")


if __name__ == "__main__":
    main()