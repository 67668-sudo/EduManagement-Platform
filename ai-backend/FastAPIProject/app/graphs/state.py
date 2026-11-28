from typing import TypedDict, Literal, NotRequired, Annotated

from langchain_core.messages import BaseMessage

def add(old,new):
    return old + new

class AssistantState(TypedDict):

    message: str

    intents: NotRequired[list[str]]

    messages: Annotated[list[BaseMessage],add]

    replies: NotRequired[list[str]]


class AssistantContext(TypedDict):

    # 当前用户 Token
    token: str