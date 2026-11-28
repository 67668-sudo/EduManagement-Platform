from langchain_core.messages import AIMessage


class ResultNode:

    def result(self, state):

        replies = [
            message.content
            for message in state.get("messages", [])
            if isinstance(message, AIMessage)
        ]

        return {
            "replies": replies
        }


result_node = ResultNode()