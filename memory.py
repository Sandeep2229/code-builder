import chromadb
import json
import uuid

client = chromadb.PersistentClient(path="./chroma_memory")
collection = client.get_or_create_collection(name="agent_reasoning")

def save_to_chroma(reasoning_log):
    if not reasoning_log:
        return
    for entry in reasoning_log:
        collection.add(
            documents=[entry["reasoning"]],
            metadatas=[{
                "agent": entry["agent"],
                "revision": str(entry["revision"])
            }],
            ids=[str(uuid.uuid4())]
        )

def search_memory(bug_description: str, agent_name: str, n_results: int = 3):
    results = collection.query(
        query_texts=[bug_description],
        n_results=n_results,
        where={"agent": agent_name}
    )
    if results and results["documents"]:
        return results["documents"][0]
    return []