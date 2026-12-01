
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

from app.graphs.state import AssistantState
from app.agents.intent_agent import create_intent_agent

load_dotenv()


class IntentNode:

    def __init__(self):
        self.model = init_chat_model("deepseek-flash")

    async def intent(self, state: AssistantState):

        agent = create_intent_agent(self.model)

        # 获取外层 Graph 的完整历史记录
        messages = state.get("messages", [])

        # 将完整历史记录交给意图识别 Agent
        response = await agent.ainvoke({
            "messages": messages
        })

        result = response["messages"][-1].content.strip()

        if result in ["clazz", "student", "dept", "emp"]:
            return {
                "intents": [result]
            }

        return {
            "intents": ["result"]
        }


intent_node = IntentNode()
