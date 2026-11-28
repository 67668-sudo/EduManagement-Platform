from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage, AIMessage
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
        # 从 State 获取用户消息
        message = state["message"]

        # 从 Context 获取用户 Token
        token = runtime.context["token"]

        # 获取当前用户可以使用的工具
        tools = create_clazz_tools(token)

        # 创建 Agent
        agent = create_clazz_agent(
            model=self.model,
            tools=tools
        )

        # 调用 Agent
        result = await agent.ainvoke({
            "messages": [
                HumanMessage(content=message)
            ]
        })

        # 获取 Agent 最终回答
        content = result["messages"][-1].content

        # 将结果追加到 Graph 的 messages
        return {
            "messages": [
                AIMessage(content=content, name="clazz")
            ]
        }


clazz_node = ClazzNode()
