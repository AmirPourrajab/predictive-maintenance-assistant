import chromadb
from chromadb.utils import embedding_functions
from config import Config
from knowledge_base import DOCUMENTS

Config.CHROMA_PATH.mkdir(parents=True, exist_ok=True)
client = chromadb.PersistentClient(path=str(Config.CHROMA_PATH))
embedding_function = embedding_functions.DefaultEmbeddingFunction()
collection = client.get_or_create_collection(name="maintenance_manuals", embedding_function=embedding_function)
if collection.count() == 0:
    collection.upsert(
        ids=[f"doc_{index}" for index in range(len(DOCUMENTS))],
        documents=DOCUMENTS,
    )

def search(query, n_results=3):
    query = str(query).strip()
    if not query or collection.count() == 0:
        return []
    result = collection.query(query_texts=[query], n_results=min(max(int(n_results), 1), collection.count()))
    return result.get("documents", [[]])[0]
