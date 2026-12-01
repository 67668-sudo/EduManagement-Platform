
from typing import Callable, Any, Literal

from langgraph.graph import StateGraph, START, END

from app.graphs.state import AssistantState, AssistantContext
from app.graphs.nodes.clazz_node import clazz_node
from app.graphs.nodes.intent_node import intent_node
from app.graphs.nodes.result_node import result_node
from app.graphs.nodes.student_node import student_node
from app.graphs.nodes.dept_node import dept_node
from app.graphs.nodes.emp_node import emp_node

class MainGraph:

    def mainGraph(self, checkpointer):
        def route_by_intent(state: AssistantState):
            intents = state.get("intents", [])

            targets = [
                intent
                for intent in intents
                if intent in ["clazz","student","dept","emp"]
            ]
            print("targets开始")
            print(targets)
            print("targets结束")
            return targets or ["result"]

        builder = StateGraph(state_schema=AssistantState, context_schema=AssistantContext)
        builder.add_node("intent", intent_node.intent)
        builder.add_node("clazz", clazz_node.clazz)
        builder.add_node("student", student_node.student)
        builder.add_node("dept",dept_node.dept)
        builder.add_node("emp", emp_node.emp)
        builder.add_node("result", result_node.result)

        builder.add_edge(START, "intent")
        builder.add_conditional_edges("intent", route_by_intent)
        builder.add_edge("clazz", "result")
        builder.add_edge("student", "result")
        builder.add_edge("dept", "result")
        builder.add_edge("emp", "result")
        builder.add_edge("result", END)
        graph = builder.compile(checkpointer=checkpointer)
        return graph

