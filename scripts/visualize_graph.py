from llm_service.orchestration.graph import workflow
from langgraph.checkpoint.memory import MemorySaver

# Compile the graph (checkpointer doesn't matter for visualization structure)
app = workflow.compile()

# Get the mermaid graph definition
mermaid_graph = app.get_graph().draw_mermaid()

print(mermaid_graph)
