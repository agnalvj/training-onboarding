"""Three-node LangGraph example using the local LiteLLM proxy alias."""

from typing import TypedDict

from langgraph.graph import END, StateGraph
from openai import OpenAI


# LiteLLM serves this stable alias and routes it to DeepSeek Flash.
client = OpenAI(base_url="http://localhost:4000", api_key="sk-local")
MODEL_NAME = "local-llama"


class AgentState(TypedDict):
    input: str
    intent: str
    output: str


def classify(state: AgentState) -> dict[str, str]:
    """Classify the request as order_status or general."""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0,
        messages=[
            {
                "role": "system",
                "content": (
                    "Classify the user's request as exactly one of: "
                    "order_status or general. Return only that label."
                ),
            },
            {"role": "user", "content": state["input"]},
        ],
    )
    raw_intent = (response.choices[0].message.content or "").strip().casefold()
    intent = "order_status" if "order_status" in raw_intent else "general"
    return {"intent": intent}


def tool_call(state: AgentState) -> dict[str, str]:
    """Return a mock tool result for order-status requests."""
    if "order_status" in state["intent"]:
        return {"output": "Mock tool result: Order #1234 is out for delivery."}
    return {"output": ""}


def respond(state: AgentState) -> dict[str, str]:
    """Call the model only when the mock tool did not produce an output."""
    if state["output"]:
        return {"output": state["output"]}

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": state["input"]}],
    )
    return {"output": response.choices[0].message.content or ""}


builder = StateGraph(AgentState)
builder.add_node("classify", classify)
builder.add_node("tool_call", tool_call)
builder.add_node("respond", respond)
builder.set_entry_point("classify")
builder.add_edge("classify", "tool_call")
builder.add_edge("tool_call", "respond")
builder.add_edge("respond", END)
graph = builder.compile()


if __name__ == "__main__":
    initial_state: AgentState = {
        "input": "Can you check the status of my order?",
        "intent": "",
        "output": "",
    }
    result = graph.invoke(initial_state)
    print(result["output"])
