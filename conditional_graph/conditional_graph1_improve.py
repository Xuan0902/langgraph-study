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


# 第一组计算节点
def add_node1(state: AgentState):
    return {
        "finalNumber1": state["number1"] + state["number2"]
    }


def subtract_node1(state: AgentState):
    return {
        "finalNumber1": state["number1"] - state["number2"]
    }


# 第二组计算节点
def add_node2(state: AgentState):
    return {
        "finalNumber2": state["number3"] + state["number4"]
    }


def subtract_node2(state: AgentState):
    return {
        "finalNumber2": state["number3"] - state["number4"]
    }


# 决策节点（语义明确）
def decide_operation1(state: AgentState):
    return {}


def decide_operation2(state: AgentState):
    return {}


# 路由函数
def router1(state: AgentState):
    if state["operation1"] == "+":
        return "addition_operation1"
    elif state["operation1"] == "-":
        return "subtraction_operation1"


def router2(state: AgentState):
    if state["operation2"] == "+":
        return "addition_operation2"
    elif state["operation2"] == "-":
        return "subtraction_operation2"


# 构建图
graph = StateGraph(AgentState)

# 添加节点
graph.add_node("decide1", decide_operation1)
graph.add_node("decide2", decide_operation2)

graph.add_node("add_node1", add_node1)
graph.add_node("subtract_node1", subtract_node1)

graph.add_node("add_node2", add_node2)
graph.add_node("subtract_node2", subtract_node2)

# 开始
graph.add_edge(START, "decide1")

# 第一轮路由
graph.add_conditional_edges(
    "decide1",
    router1,
    {
        "addition_operation1": "add_node1",
        "subtraction_operation1": "subtract_node1"
    }
)

# 第一轮结束进入第二轮决策
graph.add_edge("add_node1", "decide2")
graph.add_edge("subtract_node1", "decide2")

# 第二轮路由
graph.add_conditional_edges(
    "decide2",
    router2,
    {
        "addition_operation2": "add_node2",
        "subtraction_operation2": "subtract_node2"
    }
)

# 结束
graph.add_edge("add_node2", END)
graph.add_edge("subtract_node2", END)

# 编译
app = graph.compile()

# 初始状态
agent_state = {
    "number1": 10,
    "number2": 5,
    "number3": 7,
    "number4": 2,
    "operation1": "-",
    "operation2": "+",
    "finalNumber1": 0,
    "finalNumber2": 0
}

# 执行
res = app.invoke(agent_state)

print(res)
