from typing import TypedDict, Annotated
import operator

from langgraph.graph import StateGraph
from langgraph.constants import START, END


# State
class SearchState(TypedDict):
    query: str
    docs: Annotated[list[str], operator.add]
    final_docs: list[str]


# 准备节点
def prepare_node(state: SearchState):
    print("开始检索...")
    return {}


# 商品库检索
def search_product_db(state: SearchState):
    query = state["query"]

    return {
        "docs": [
            f"商品库结果1：{query}",
            f"商品库结果2：{query}"
        ]
    }


# 评论库检索
def search_review_db(state: SearchState):
    query = state["query"]

    return {
        "docs": [
            f"评论库结果1：{query}",
            f"评论库结果2：{query}"
        ]
    }


# FAQ库检索
def search_faq_db(state: SearchState):
    query = state["query"]

    return {
        "docs": [
            f"FAQ库结果1：{query}",
            f"FAQ库结果2：{query}"
        ]
    }


# 汇总排序节点
def rank_docs(state: SearchState):
    docs = state["docs"]

    sorted_docs = sorted(docs)

    return {
        "final_docs": sorted_docs
    }


# 构建图
graph = StateGraph(SearchState)

# 注册节点
graph.add_node("prepare_node", prepare_node)
graph.add_node("search_product_db", search_product_db)
graph.add_node("search_review_db", search_review_db)
graph.add_node("search_faq_db", search_faq_db)
graph.add_node("rank_docs", rank_docs)


# 开始
graph.add_edge(START, "prepare_node")


# 并行分叉（fan-out）
graph.add_edge("prepare_node", "search_product_db")
graph.add_edge("prepare_node", "search_review_db")
graph.add_edge("prepare_node", "search_faq_db")


# 汇聚（fan-in）
graph.add_edge("search_product_db", "rank_docs")
graph.add_edge("search_review_db", "rank_docs")
graph.add_edge("search_faq_db", "rank_docs")


# 结束
graph.add_edge("rank_docs", END)


# 编译
app = graph.compile()


# 执行
result = app.invoke({
    "query": "iPhone",
    "docs": [],
    "final_docs": []
})

print(result)