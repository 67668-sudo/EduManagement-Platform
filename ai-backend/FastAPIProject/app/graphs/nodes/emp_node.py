from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.runtime import Runtime
from app.graphs.state import AssistantState, AssistantContext
from app.agents.emp_agent import create_emp_agent
from app.tools.emp_tools import create_emp_tools
load_dotenv()
class EmpNode:

    def __init__(self):
        self.model = init_chat_model("deepseek-flash")

    async def emp(self, state: AssistantState, runtime: Runtime[AssistantContext]):

        message = state["message"]

        token = runtime.context["token"]

        tools = create_emp_tools(token)

        agent = create_emp_agent(self.model,tools)

        result = await agent.ainvoke({
            "messages":[HumanMessage(content=message)]
        })

        response = result["messages"][-1].content

        return {
            "messages":[AIMessage(content=response)]
        }
emp_node = EmpNode()