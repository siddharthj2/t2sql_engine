import re
import os
from typing import List, Dict
from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma
from llm_service.rag.embedding import embeddings
from llm_service.config.settings import settings

def parse_schema_file(schema_text: str) -> List[Dict]:
    """
    Parses the schema text file into structured table objects.
    """
    tables = []
    # Split by table separator
    raw_tables = schema_text.split("===TABLE_START===")
    
    for raw_table in raw_tables:
        if not raw_table.strip():
            continue
            
        # Extract Table Name
        name_match = re.search(r"Table Name: (\w+)", raw_table)
        if not name_match:
            continue
        table_name = name_match.group(1)
        
        # Extract Description
        desc_match = re.search(r"Description: (.*?)\n", raw_table)
        description = desc_match.group(1) if desc_match else ""
        
        # Extract Columns Section
        columns_section = ""
        if "Columns:" in raw_table:
            columns_part = raw_table.split("Columns:")[1]
            if "Relationships:" in columns_part:
                columns_section = columns_part.split("Relationships:")[0].strip()
            elif "===TABLE_END===" in columns_part:
                columns_section = columns_part.split("===TABLE_END===")[0].strip()
                
        # Extract Relationships Section
        relationships_section = ""
        if "Relationships:" in raw_table:
            rel_part = raw_table.split("Relationships:")[1]
            if "===TABLE_END===" in rel_part:
                relationships_section = rel_part.split("===TABLE_END===")[0].strip()
        
        tables.append({
            "name": table_name,
            "description": description,
            "columns": columns_section,
            "relationships": relationships_section,
            "raw": raw_table
        })
        
    return tables

def create_chunks(tables: List[Dict]) -> List[Document]:
    """
    Implements the requested chunking strategy:
    1. Core Overview (Description)
    2. Column Details
    3. Relationships
    """
    documents = []
    
    for table in tables:
        # 1. Core Overview Chunk
        core_content = f"Table: {table['name']}\nDescription: {table['description']}\nType: Core Table Overview"
        documents.append(Document(
            page_content=core_content,
            metadata={"type": "core", "table": table['name']}
        ))
        
        # 2. Columns Chunk
        # If columns are too long, we might need to split them, but for now assuming they fit in 1-2 chunks
        # The user mentioned 30-35 chunks for columns across 25 tables, so roughly 1-2 per table.
        if table['columns']:
            # Simple split if very long (heuristic: > 1000 chars)
            if len(table['columns']) > 1000:
                mid = len(table['columns']) // 2
                # Find nearest newline
                split_idx = table['columns'].find('\n', mid)
                col_chunk_1 = table['columns'][:split_idx]
                col_chunk_2 = table['columns'][split_idx:]
                
                documents.append(Document(
                    page_content=f"Table: {table['name']}\nColumns (Part 1):\n{col_chunk_1}",
                    metadata={"type": "columns", "table": table['name'], "part": 1}
                ))
                documents.append(Document(
                    page_content=f"Table: {table['name']}\nColumns (Part 2):\n{col_chunk_2}",
                    metadata={"type": "columns", "table": table['name'], "part": 2}
                ))
            else:
                documents.append(Document(
                    page_content=f"Table: {table['name']}\nColumns:\n{table['columns']}",
                    metadata={"type": "columns", "table": table['name']}
                ))

        # 3. Relationships Chunk
        if table['relationships']:
            documents.append(Document(
                page_content=f"Table: {table['name']}\nRelationships:\n{table['relationships']}",
                metadata={"type": "relationships", "table": table['name']}
            ))
            
    return documents

def index_schema():
    # Load schema text
    schema_path = os.path.join(os.path.dirname(__file__), "../metadata/db_schema.txt")
    if not os.path.exists(schema_path):
        print(f"Schema file not found at {schema_path}")
        return

    with open(schema_path, "r") as f:
        schema_text = f.read()
    
    # Parse and Chunk
    tables = parse_schema_file(schema_text)
    documents = create_chunks(tables)
    
    if not documents:
        print("No documents to index.")
        return

    # Create/Update Vector Store
    print(f"Indexing {len(documents)} documents into Chroma at {settings.CHROMA_PERSIST_DIRECTORY}...")
    
    # Optional: Reset DB if needed, but Chroma handles updates well usually. 
    # For a clean slate with new strategy, it's often safer to delete the old DB folder manually or handle here.
    # We will just overwrite/add for now.
    
    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=settings.CHROMA_PERSIST_DIRECTORY
    )
    print("Indexing complete!")

if __name__ == "__main__":
    index_schema()
