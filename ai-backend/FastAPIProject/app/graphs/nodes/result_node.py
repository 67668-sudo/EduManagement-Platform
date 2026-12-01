from langchain_core.messages import AIMessage, HumanMessage


class ResultNode:

    def result(self, state):

        replies = []
        for message in reversed(state.get("messages", [])):
            if isinstance(message, HumanMessage):
                break
            if isinstance(message, AIMessage):
                replies.append(message.content)

        return {
            "replies": replies[::-1]
        }


result_node = ResultNode()
