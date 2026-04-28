from typing import TypedDict, Annotated, Literal, List, Optional
import logging

from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver

from langchain_core.messages import BaseMessage, HumanMessage, AIMessage

from llm_service.agents.sql_generation.agent import SQLGenerationAgent
from llm_service.agents.sql_execution.executor import SQLExecutor
from llm_service.agents.response_generation.agent import ResponseGenerator
from llm_service.rag.retriever import Retriever
from llm_service.agents.query_understanding.agent import QueryUnderstandingAgent


logger = logging.getLogger(__name__)


# -----------------------------
# Helpers
# -----------------------------

def trim_messages(messages: List[BaseMessage], keep_last_turns: int = 3) -> List[BaseMessage]:
    """
    Keep only the last N turns.
    A turn is approx (Human + AI) => 2 messages.
    So keep_last_turns=3 keeps roughly last 6 messages.
    """
    if not messages:
        return []
    keep_last_messages = keep_last_turns * 2
    return messages[-keep_last_messages:]


# -----------------------------
# State
# -----------------------------

class AgentState(TypedDict):
    # Conversation history (this is what will be persisted by checkpointer)
    messages: Annotated[List[BaseMessage], add_messages]

    # Current user query
    query: str

    # Retrieval context
    context: Optional[str]

    # SQL pipeline variables
    sql_query: Optional[str]
    sql_result: Optional[str]
    error: Optional[str]

    # Flow controls
    iterations: int
    intent: str
    status: str  # "pending", "DONE", etc.


# -----------------------------
# Nodes
# -----------------------------

def store_user_message(state: AgentState):
    return {
        "messages": [HumanMessage(content=state["query"])],
        "iterations": 0,
        "status": "pending",
        "error": None,
        "sql_result": None,
        "sql_query": None,
        "context": None,
    }



def classify_intent(state: AgentState):
    logger.info("Classifying intent...")
    agent = QueryUnderstandingAgent()

    analysis = agent.analyze(state["query"])
    intent = analysis.get("intent", "CHAT")

    return {"intent": intent}


def retrieve(state: AgentState):
    logger.info("Retrieving context...")
    retriever = Retriever()

    query = state["query"]
    context = retriever.get_context(query)

    return {"context": context}


def supervisor(state: AgentState):
    logger.info("Supervisor (SQL Generation)...")
    agent = SQLGenerationAgent()

    error = state.get("error")
    sql_result = state.get("sql_result")

    # ✅ trimmed conversation memory
    history = trim_messages(state.get("messages", []), keep_last_turns=5)

    output = agent.generate(
        query=state["query"],
        context=state.get("context"),
        history=history,
        error=error,
        sql_result=sql_result if not error else None,
        sql_query=state.get("sql_query")
    )

    if output == "DONE":
        return {
            "status": "DONE",
            # Optional trace message
            "messages": [AIMessage(content="✅ SQL confirmed. Moving to final response generation.")]
        }

    # ✅ store SQL attempt in memory
    attempt_no = state["iterations"] + 1
    return {
        "sql_query": output,
        "iterations": attempt_no,
        "error": None,
        "sql_result": None,
        "status": "pending",
        "messages": [
            AIMessage(
                content=(
                    f"🧠 SQL Supervisor Attempt {attempt_no}\n"
                    f"Generated SQL:\n```sql\n{output}\n```"
                )
            )
        ],
    }



def execute_sql(state: AgentState):
    logger.info("Executing SQL...")
    executor = SQLExecutor()

    sql = state.get("sql_query") or ""

    try:
        result = executor.execute(sql)

        # If executor returns "Error..." strings
        if isinstance(result, str) and result.startswith("Error"):
            return {
                "error": result,
                "sql_result": None,
                "messages": [
                    AIMessage(
                        content=(
                            f"❌ SQL Execution Failed\n"
                            f"Error:\n```text\n{result}\n```"
                        )
                    )
                ],
            }

        # ✅ success
        return {
            "sql_result": result,
            "error": None,
            "messages": [
                AIMessage(
                    content=(
                        f"✅ SQL Execution Success\n"
                        f"Result (preview):\n```text\n{str(result)[:1200]}\n```"
                    )
                )
            ],
        }

    except Exception as e:
        return {
            "error": str(e),
            "sql_result": None,
            "messages": [
                AIMessage(
                    content=(
                        f"❌ SQL Execution Exception\n"
                        f"Exception:\n```text\n{str(e)}\n```"
                    )
                )
            ],
        }


def filter_chat_history(messages: List[BaseMessage]) -> List[BaseMessage]:
    cleaned = []
    for m in messages:
        if isinstance(m, AIMessage):
            txt = (m.content or "")
            if "SQL Supervisor Attempt" in txt:
                continue
            if "SQL Execution Failed" in txt:
                continue
            if "SQL Execution Success" in txt:
                continue
            if "SQL confirmed" in txt:
                continue
        cleaned.append(m)
    return cleaned



def summarize(state: AgentState):
    """
    Final response generator.
    Uses filtered + trimmed history for CHAT flow.
    """
    logger.info("Summarizing/Generating response...")
    agent = ResponseGenerator()

    # Common: get context if available
    context = state.get("context")

    if state.get("intent") == "CHAT":
        cleaned = filter_chat_history(state.get("messages", []))
        history = trim_messages(cleaned, keep_last_turns=5)
        response = agent.generate_chat_response(state["query"], history=history, context=context)

    else:
        # SQL flow
        cleaned = filter_chat_history(state.get("messages", []))
        history = trim_messages(cleaned, keep_last_turns=5)
        
        response = agent.generate_from_data(
            query=state["query"],
            sql_query=state.get("sql_query"),
            sql_result=state.get("sql_result"),
            error=state.get("error"),
            history=history,
            context=context
        )

    return {"messages": [AIMessage(content=response)]}



# -----------------------------
# Routing Logic
# -----------------------------

def route_intent(state: AgentState) -> Literal["retrieve", "summarize"]:
    if state.get("intent") == "SQL":
        return "retrieve"
    return "summarize"


def check_supervisor_output(state: AgentState) -> Literal["execute_sql", "summarize"]:
    if state.get("status") == "DONE":
        return "summarize"

    # max retries
    if state["iterations"] >= 3:
        logger.error("Max retries reached.")
        return "summarize"

    return "execute_sql"


# -----------------------------
# Build Graph
# -----------------------------

workflow = StateGraph(AgentState)

workflow.add_node("store_user_message", store_user_message)
workflow.add_node("classify_intent", classify_intent)
workflow.add_node("retrieve", retrieve)
workflow.add_node("supervisor", supervisor)
workflow.add_node("execute_sql", execute_sql)
workflow.add_node("summarize", summarize)

# ✅ Correct entry point to ensure HumanMessage is saved
workflow.set_entry_point("store_user_message")

workflow.add_edge("store_user_message", "classify_intent")

workflow.add_conditional_edges("classify_intent", route_intent)

workflow.add_edge("retrieve", "supervisor")

workflow.add_conditional_edges("supervisor", check_supervisor_output)

workflow.add_edge("execute_sql", "supervisor")

workflow.add_edge("summarize", END)


# -----------------------------
# Compile with MemorySaver
# -----------------------------

checkpointer = MemorySaver()
app = workflow.compile(checkpointer=checkpointer)


# -----------------------------
# Example invoke function
# -----------------------------

def run_agent(user_query: str, thread_id: str):
    result = app.invoke(
        {"query": user_query},
        config={"configurable": {"thread_id": thread_id}}
    )
    return result

