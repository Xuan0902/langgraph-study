from typing import TypedDict

from langgraph.graph import StateGraph
from langgraph.constants import START, END


class AgentState(TypedDict):
    question: str
    thought: str
    need_tool: bool
    tool_result: str
    final_answer: str
    step_count: int


# 思考节点（模拟LLM）
def think_node(state: AgentState):
    question = state["question"]
    tool_result = state["tool_result"]
    step_count = state["step_count"]

    # 第一次思考：决定要不要工具
    if step_count == 0:
        if "天气" in question:
            return {
                "thought": "这个问题需要查询天气工具",
                "need_tool": True,
                "step_count": step_count + 1
            }
        else:
            return {
                "thought": "这个问题不需要工具，可以直接回答",
                "need_tool": False,
                "step_count": step_count + 1
            }

    # 第二次思考：结合工具结果给最终答案
    return {
        "thought": f"我已经拿到工具结果：{tool_result}，可以直接回答了",
        "need_tool": False,
        "step_count": step_count + 1
    }


# 路由：判断是否调用工具
def tool_router(state: AgentState):
    if state["need_tool"]:
        return "use_tool"
    return "direct_answer"


# 工具节点（模拟天气API）
def weather_tool_node(state: AgentState):
    question = state["question"]

    if "北京" in question:
        return {
            "tool_result": "北京今天晴天，25度"
        }

    return {
        "tool_result": "未知城市天气"
    }


# 最终回答节点
def answer_node(state: AgentState):
    tool_result = state["tool_result"]

    if tool_result:
        return {
            "final_answer": f"根据查询结果：{tool_result}"
        }

    return {
        "final_answer": "这是直接回答的结果"
    }


# 构建图
graph = StateGraph(AgentState)

graph.add_node("think_node", think_node)
graph.add_node("weather_tool_node", weather_tool_node)
graph.add_node("answer_node", answer_node)


# 开始
graph.add_edge(START, "think_node")


# 思考后判断
graph.add_conditional_edges(
    "think_node",
    tool_router,
    {
        "use_tool": "weather_tool_node",
        "direct_answer": "answer_node"
    }
)


# 工具执行完，再回去思考（loop）
graph.add_edge("weather_tool_node", "think_node")


# 最终回答
graph.add_edge("answer_node", END)


# 编译
app = graph.compile()


# 执行
result = app.invoke({
    "question": "北京天气怎么样？",
    "thought": "",
    "need_tool": False,
    "tool_result": "",
    "final_answer": "",
    "step_count": 0
})

print(result)