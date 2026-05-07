from typing import TypedDict

from langgraph.constants import START, END
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    number1: int
    number2: int
    add_result: int
    sub_result: int
    final_result: str


def add_node(state: AgentState):
    print("add_node")
    return {
        "add_result": state["number1"] + state["number2"]
    }


def sub_node(state: AgentState):
    print("sub_node")
    return {
        "sub_result": state["number1"] - state["number2"]
    }


def summary_node(state: AgentState):
    return {
        "final_result": f"""
        加法结果：{state["add_result"]}
        减法结果：{state["sub_result"]}
        """
    }


def prepare_node(state: AgentState):
    return {}


graph = StateGraph(AgentState)
graph.add_node("add_node", add_node)
graph.add_node("sub_node", sub_node)
graph.add_node("prepare_node", prepare_node)
graph.add_node("summary_node", summary_node)

graph.add_edge(START, "prepare_node")
graph.add_edge("prepare_node", "add_node")
graph.add_edge("prepare_node", "sub_node")
graph.add_edge("sub_node", "summary_node")
graph.add_edge("add_node", "summary_node")
graph.add_edge("summary_node", END)

app = graph.compile()
result = app.invoke({
    "number1": 10,
    "number2": 5
})
print(f'{result = }')
