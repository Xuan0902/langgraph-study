import random
from typing import TypedDict, List

from langgraph.constants import END, START
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    player_name: str
    target_number: int
    guesses: List[int]
    step: int
    hint: str
    max_steps: int
    min: int
    max: int


def setup_node(state: AgentState):
    player_name = state.get("player_name", "Player")
    return {
        "player_name": f"Welcome! {player_name}",
        "target_number": random.randint(state["min"], state["max"]),
        "step": 0,
        "guesses": [],
        "hint": 'start'
    }


def guess_node(state: AgentState):
    guess = random.randint(state["min"], state["max"])
    target = state["target_number"]
    state["guesses"].append(guess)
    if guess == target:
        state['hint'] = 'yes'
    elif guess < target:
        state["hint"] = 'low'
        state["min"] = max(state["min"], state["min"] + 1)
    else:
        state["hint"] = 'high'
        state["max"] = min(state["max"], state["max"] - 1)
    return {
        "guesses": state["guesses"],
        "step": state["step"] + 1,
        "hint": state["hint"]
    }


def continue_route(state: AgentState):
    if state["max_steps"] <= state["step"]:
        print("max steps reached")
        return 'end'
    else:
        if state["hint"] == 'yes':
            print("correct guess")
            return 'end'
        else:
            return 'guess'


graph = StateGraph(AgentState)
graph.add_node("setup_node", setup_node)
graph.add_node("guess_node", guess_node)
graph.add_edge(START, "setup_node")
graph.add_edge("setup_node", "guess_node")
graph.add_conditional_edges(
    "guess_node",
    continue_route,
    {
        "end": END,
        "guess": "guess_node"
    }
)
app = graph.compile()
state = AgentState(
    player_name="Alice",  # 添加这一行
    min=1,
    max=20,
    max_steps=10,
    target_number=0,  # 占位符，会在 setup_node 中被覆盖
    guesses=[],  # 占位符
    step=0,  # 占位符
    hint="start"  # 占位符
)
res = app.invoke(state)
print(f'{res = }')
