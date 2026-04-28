from llm_service.orchestration.graph import workflow
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import HumanMessage
import logging
import uuid

logger = logging.getLogger(__name__)

class ChatPipeline:
    def __init__(self):
        self.memory = MemorySaver()
        self.app = workflow.compile(checkpointer=self.memory)

    def process(self, query: str, session_id: str = "default"):
        config = {"configurable": {"thread_id": session_id}}
        
        # Initial state
        inputs = {
            "query": query,
            "messages": [HumanMessage(content=query)],
            "iterations": 0,
            "error": None
        }
        
        # Invoke the graph
        # We use invoke to get the final state
        final_state = self.app.invoke(inputs, config=config)
        
        # Extract response from final state
        # The response is usually the last message content or in sql_result depending on path
        
        response = "I'm sorry, I couldn't process that."
        if final_state.get("messages") and len(final_state["messages"]) > 0:
            last_message = final_state["messages"][-1]
            response = last_message.content
        elif final_state.get("sql_result"):
             # Fallback if message wasn't appended correctly (though summarize/general_chat do it)
             response = str(final_state["sql_result"])

        return {
            "response": response,
            "sql": final_state.get("sql_query"),
            "data": final_state.get("sql_result") if final_state.get("intent") == "SQL" else None,
            "intent": final_state.get("intent")
        }
