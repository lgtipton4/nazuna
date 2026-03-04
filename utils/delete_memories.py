from chromadb.config import Settings
import chromadb

def delete_all_memories(db_path="./memories/chroma.db", collection_name="neuro_collection"):
    # Connect to the ChromaDB persistent database
    client = chromadb.PersistentClient(path=db_path, settings=Settings(anonymized_telemetry=False))
    
    # Get the collection
    collection = client.get_or_create_collection(name=collection_name)
    
    # Reset the collection, which deletes all memories
    client.reset()  # This resets the entire database
    client.get_or_create_collection(name=collection_name)  # Recreate the empty collection
    
    print(f"All memories in '{collection_name}' have been deleted.")

if __name__ == "__main__":
    delete_all_memories()