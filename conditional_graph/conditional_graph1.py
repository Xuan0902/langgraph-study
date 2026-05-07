from typing import TypedDict

from langgraph.constants import START, END
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    number1: int
    number2: int
    number3: int
    number4: int
    operation1: str
    operation2: str
    finalNumber1: int
    finalNumber2: int


def add_node1(state: AgentState) -> AgentState:
    state["finalNumber1"] = state["number1"] + state["number2"]
    return state


def subtract_node1(state: AgentState) -> AgentState:
    state["finalNumber1"] = state["number1"] - state["number2"]
    return state


def add_node2(state: AgentState) -> AgentState:
    state["finalNumber2"] = state["number3"] + state["number4"]
    return state


def subtract_node2(state: AgentState) -> AgentState:
    state["finalNumber2"] = state["number3"] - state["number4"]
    return state


def router1(state: AgentState) -> str | None:
    operation = state["operation1"]
    if operation == '+':
        return 'addition_operation1'
    elif operation == '-':
        return 'subtraction_operation1'
    return None


def router2(state: AgentState) -> str | None:
    operation = state["operation2"]
    if operation == '+':
        return 'addition_operation2'
    elif operation == '-':
        return 'subtraction_operation2'
    return None


graph = StateGraph(AgentState)

graph.add_node("add_node1", add_node1)
graph.add_node("subtract_node1", subtract_node1)
graph.add_node("add_node2", add_node2)
graph.add_node("subtract_node2", subtract_node2)
graph.add_node("router1", lambda state: state)
graph.add_node("router2", lambda state: state)

graph.add_edge(START, "router1")
graph.add_conditional_edges("router1", router1, {
    "addition_operation1": "add_node1",
    "subtraction_operation1": "subtract_node1"
})
graph.add_edge("add_node1", "router2")
graph.add_edge("subtract_node1", "router2")
graph.add_conditional_edges("router2", router2, {
    "addition_operation2": "add_node2",
    "subtraction_operation2": "subtract_node2"
})
graph.add_edge("add_node2", END)
graph.add_edge("subtract_node2", END)

app = graph.compile()
agent_state = AgentState(number1=10, operation1="-", number2=5, number3=7, number4=2, operation2='+', finalNumber1=0,
                         finalNumber2=0)
res = app.invoke(agent_state)
print(f'{res = }')
