from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage
from langgraph.runtime import Runtime

from app.graphs.state import AssistantState, AssistantContext
from app.tools.clazz_tools import create_clazz_tools
from app.agents.clazz_agent import create_clazz_agent


load_dotenv()


class ClazzNode:

    def __init__(self):
        self.model = init_chat_model("deepseek-flash")

    async def clazz(
        self,
        state: AssistantState,
        runtime: Runtime[AssistantContext]
    ):

        token = runtime.context["token"]


        tools = create_clazz_tools(token)

        agent = create_clazz_agent(
            model=self.model,
            tools=tools
        )
        result = await agent.ainvoke(
            {
                "messages": state.get("messages", [])
            }
        )

        content = result["messages"][-1].content

        return {
            "messages": [
                AIMessage(content=content, name="clazz")
            ]
        }


clazz_node = ClazzNode()
