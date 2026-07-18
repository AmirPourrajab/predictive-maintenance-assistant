import chromadb
from chromadb.utils import embedding_functions
from config import Config

DOCUMENTS = [
    "High vibration usually indicates bearing wear or shaft misalignment.",
    "Low oil pressure may indicate lubrication pump failure.",
    "High motor current may indicate overload or mechanical blockage.",
    "High temperature can be caused by insufficient cooling.",
    "Low RPM may indicate drive system problems.",
    "Inspect bearings every 2000 operating hours.",
    "Replace the oil filter every 500 operating hours.",
    "Check shaft alignment after bearing replacement.",
    "Inspect electrical terminals for loose connections.",
    "Monitor vibration trends weekly.",
]

def build_knowledge_base():
    Config.CHROMA_PATH.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(Config.CHROMA_PATH))
    embedding_function = embedding_functions.DefaultEmbeddingFunction()
    collection = client.get_or_create_collection(name="maintenance_manuals", embedding_function=embedding_function)
    ids = [f"doc_{index}" for index in range(len(DOCUMENTS))]
    collection.upsert(ids=ids, documents=DOCUMENTS)
    return collection.count()

if __name__ == "__main__":
    print(f"Knowledge base document count: {build_knowledge_base()}")
