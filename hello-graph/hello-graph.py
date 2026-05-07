from typing import TypedDict, List

from langgraph.graph import StateGraph


class AgentState(TypedDict):
    name: str
    values: List
    result: str


def process_node(state: AgentState) -> AgentState:
    state["result"] = f"Hi {state["name"]}, the sum is {sum(state["values"])}"
    return state


graph = StateGraph(AgentState)
graph.add_node("process_node", process_node)
graph.set_entry_point("process_node")
graph.set_finish_point("process_node")
app = graph.compile()

result = app.invoke({"name": "Tom", "values": [1, 2, 3, 4]})
print(f'{result = }')
