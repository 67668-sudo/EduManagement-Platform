from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.runtime import Runtime
from pydantic import tools

from app.graphs.state import AssistantState, AssistantContext
from app.agents.dept_agent import create_dept_agent
from app.tools.dept_tools import create_dept_tools

class DeptNode:

    def __init__(self):
        self.model = init_chat_model("deepseek-flash")

    async def dept(self,
                   state: AssistantState,
                   runtime: Runtime[AssistantContext]):

        message = state["message"]

        token = runtime.context["token"]

        tools = create_dept_tools(token)

        agent = create_dept_agent(self.model, tools)

        result = await agent.ainvoke({
            "messages":[HumanMessage(content=message)]
        })

        response = result["messages"][-1].content

        return {
            "messages":[AIMessage(content=response)]
        }

dept_node = DeptNode()
