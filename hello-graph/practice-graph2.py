from functools import reduce
from typing import TypedDict, List, Literal

from langgraph.graph import StateGraph


class AgentState(TypedDict):
    name: str
    values: List
    operation: Literal['*', '+']
    result: str


def process_node(state: AgentState) -> AgentState:
    state_operation = state["operation"]
    state_values = state["values"]
    state_name = state["name"]
    if state_operation == '+':
        res = sum(state_values)
    else:  # '*'
        res = reduce(lambda x, y: x * y, state_values)
    state["result"] = f"Hi {state_name}, your answer is: {res}"
    return state


graph = StateGraph(AgentState)
graph.add_node("process_node", process_node)
graph.set_entry_point("process_node")
graph.set_finish_point("process_node")
app = graph.compile()
result = app.invoke({"name": "Jack Sparrow", "values": [1, 2, 3, 4], "operation": "*"})
print(f'{result["result"] = }')
