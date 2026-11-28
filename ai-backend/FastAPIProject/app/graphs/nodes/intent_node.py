from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage

from app.graphs.state import AssistantState

from app.agents.intent_agent import create_intent_agent

load_dotenv()

class IntentNode:

    def __init__(self):
        self.model = init_chat_model("deepseek-flash")

    async def intent(self, state: AssistantState):

        agent = create_intent_agent(self.model)

        response = await agent.ainvoke({"messages":[HumanMessage(content=state["message"])]})
        result = response["messages"][-1].content

        if result in ["clazz", "student", "dept", "emp"]:
            return {
                "intents": [result]
            }
        else:
            return {
                "intents": ["other"]
            }

intent_node = IntentNode()
