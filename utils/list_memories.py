from chromadb.config import Settings
import chromadb
import json

def list_memories(db_path="./memories/chroma.db", collection_name="neuro_collection"):
    # Connect to the ChromaDB persistent database
    client = chromadb.PersistentClient(path=db_path, settings=Settings(anonymized_telemetry=False))
    
    # Get the collection
    collection = client.get_or_create_collection(name=collection_name)
    
    # Retrieve all memories
    memories = collection.get()
    
    # Print out each memory
    for i in range(len(memories["ids"])):
        print(f"ID: {memories['ids'][i]}")
        print(f"Document: {memories['documents'][i]}")
        print(f"Metadata: {json.dumps(memories['metadatas'][i], indent=2)}")
        print("-" * 50)

if __name__ == "__main__":
    list_memories()