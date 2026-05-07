import operator
from typing import TypedDict, Annotated

from langgraph.graph import StateGraph, START, END


# ============ 定义自定义 Reducer ============
def smart_merge_docs(existing: list[dict], new: list[dict]) -> list[dict]:
    """
    智能合并文档：
    1. 根据 id 去重
    2. 按 score（相关性分数）降序排序
    3. 只保留前 3 条
    """
    if existing is None:
        existing = []

    # 合并所有文档
    all_docs = existing + new

    # 用字典去重（后面的覆盖前面的，但这里我们保留第一个出现的）
    unique_docs = {}
    for doc in all_docs:
        doc_id = doc["id"]
        if doc_id not in unique_docs:
            unique_docs[doc_id] = doc

    # 按分数排序，取前3
    sorted_docs = sorted(unique_docs.values(), key=lambda x: x["score"], reverse=True)

    return sorted_docs[:3]


# ============ 定义 State ============
class SearchState(TypedDict):
    query: str
    # 使用内置 reducer（简单累加）
    simple_docs: Annotated[list[str], operator.add]
    # 使用自定义 reducer（去重+排序+限制数量）
    smart_docs: Annotated[list[dict], smart_merge_docs]


# ============ 三个检索节点 ============
def search_engine_A(state: SearchState):
    query = state["query"]
    print(f"\n[引擎A] 检索: {query}")

    return {
        "simple_docs": [f"A1: {query}", f"A2: {query}"],
        "smart_docs": [
            {"id": "doc1", "title": "iPhone 15 评测", "score": 0.95},
            {"id": "doc2", "title": "iPhone 15 价格", "score": 0.88}
        ]
    }


def search_engine_B(state: SearchState):
    query = state["query"]
    print(f"[引擎B] 检索: {query}")

    return {
        "simple_docs": [f"B1: {query}", f"B2: {query}"],
        "smart_docs": [
            {"id": "doc2", "title": "iPhone 15 价格", "score": 0.92},  # 重复的 doc2，但分数更高
            {"id": "doc3", "title": "iPhone 15 购买指南", "score": 0.87}
        ]
    }


def search_engine_C(state: SearchState):
    query = state["query"]
    print(f"[引擎C] 检索: {query}")

    return {
        "simple_docs": [f"C1: {query}", f"C2: {query}"],
        "smart_docs": [
            {"id": "doc1", "title": "iPhone 15 评测", "score": 0.91},  # 重复的 doc1，分数较低
            {"id": "doc4", "title": "iPhone 15 对比14", "score": 0.89}
        ]
    }


# ============ 汇总节点 ============
def show_results(state: SearchState):
    print("\n" + "=" * 50)
    print("【内置 reducer - 简单累加】")
    for doc in state["simple_docs"]:
        print(f"  • {doc}")

    print("\n【自定义 reducer - 去重+排序+限制】")
    for doc in state["smart_docs"]:
        print(f"  • {doc['title']} (分数: {doc['score']}, ID: {doc['id']})")

    return {}


# ============ 构建图 ============
graph = StateGraph(SearchState)

# 添加节点
graph.add_node("engine_A", search_engine_A)
graph.add_node("engine_B", search_engine_B)
graph.add_node("engine_C", search_engine_C)
graph.add_node("show", show_results)

# 并行执行三个搜索引擎
graph.add_edge(START, "engine_A")
graph.add_edge(START, "engine_B")
graph.add_edge(START, "engine_C")

# 汇聚到展示节点
graph.add_edge("engine_A", "show")
graph.add_edge("engine_B", "show")
graph.add_edge("engine_C", "show")

graph.add_edge("show", END)

# 编译并运行
app = graph.compile()

result = app.invoke({
    "query": "iPhone 15",
    "simple_docs": [],  # 空列表开始
    "smart_docs": []  # 空列表开始
})

print("\n" + "=" * 50)
print(f"\n最终 smart_docs 有 {len(result['smart_docs'])} 条（去重后最多3条）")
