from re import search

from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.runtime import Runtime

from app.graphs.state import AssistantState, AssistantContext
from app.tools.student_tools import create_student_tools
from app.agents.student_agent import create_student_agent


class StudentNode:

    def __init__(self):
        self.model = init_chat_model("deepseek-flash")

    async def student(self,
                state:AssistantState,
                runtime:Runtime[AssistantContext]):

        print("student node")

        message = state["message"]

        token = runtime.context["token"]

        tools = create_student_tools(token)

        agent = create_student_agent(self.model, tools)

        result = await agent.ainvoke({
            "messages":[
                HumanMessage(content=message)
            ]
        })

        response = result["messages"][-1].content

        return {
            "messages":[
                AIMessage(content=response,name="student")
            ]
        }

student_node = StudentNode()
