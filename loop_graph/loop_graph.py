from typing import TypedDict

from langgraph.constants import START, END
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    count: int
    max_steps: int


def increment_node(state: AgentState) -> AgentState:
    print(f"increment_node - {state['count']}")
    return {
        "count": state["count"] + 1
    }

# 循环条件
def loop_continue(state: AgentState):
    state_count = state["count"]
    state_max_steps = state["max_steps"]
    if state_count < state_max_steps:
        return "continue"
    else:
        return "stop"


graph = StateGraph(AgentState)

graph.add_node("inc_node", increment_node)

graph.add_edge(START, "inc_node")
graph.add_conditional_edges(
    "inc_node", # 条件起点
    loop_continue, # 条件执行的判断
    { # 路由的路径
        "continue": "inc_node",
        "stop": END
    }
)

app = graph.compile()
result = app.invoke({"count": 1, "max_steps": 5})

print(f'{result = }')
