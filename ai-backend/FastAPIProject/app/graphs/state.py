from typing import TypedDict, Literal, NotRequired, Annotated

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AssistantState(TypedDict):

    intents: NotRequired[list[str]]

    messages: Annotated[list[BaseMessage],add_messages]

    replies: NotRequired[list[str]]

class AssistantContext(TypedDict):

    token: str
