from typing import TypedDict, List

from langgraph.constants import START, END
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    name: str
    age: int
    skills: List[str]
    result: str


def greeting_node(state: AgentState) -> AgentState:
    state["result"] = f"{state["name"]} welcome to our system!"
    return state


def age_node(state: AgentState) -> AgentState:
    state["result"] = f"{state["result"]} You are {state["age"]} years old!"
    return state


def skills_node(state: AgentState) -> AgentState:
    state["result"] = f"{state["result"]} You have skills in {", ".join(state["skills"])}"
    return state


graph = StateGraph(AgentState)
graph.add_node("greeting_node", greeting_node)
graph.add_node("age_node", age_node)
graph.add_node("skills_node", skills_node)
graph.add_edge(START, "greeting_node")
graph.add_edge("greeting_node", "age_node")
graph.add_edge("age_node", "skills_node")
graph.add_edge("skills_node", END)
app = graph.compile()
state = AgentState(name="Linda", age=18, skills=["python", "langgraph"])
res = app.invoke(state)
print(f'{res["result"] = }')
