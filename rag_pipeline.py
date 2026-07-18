from rag_search import search
from llm_response import ask_llm

def run_rag(sensor_values, prediction):
    query = f"{prediction.get('status', '')} {sensor_values}"
    docs = search(query)
    return ask_llm(sensor_values, prediction, docs)
