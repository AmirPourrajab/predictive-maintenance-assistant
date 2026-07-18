from google import genai
from config import Config

def ask_llm(sensor_values, prediction, context):
    if not Config.GEMINI_API_KEY:
        return "AI report unavailable: GEMINI_API_KEY is not configured."
    prompt = f"""You are a predictive maintenance engineer.
Use only the supplied data.
Sensor values: {sensor_values}
Prediction: {prediction}
Maintenance documents: {context}
Write: 1. Problem Summary 2. Possible Causes 3. Recommended Actions"""
    client = genai.Client(api_key=Config.GEMINI_API_KEY)
    response = client.models.generate_content(model=Config.GEMINI_MODEL, contents=prompt)
    return (response.text or "AI report unavailable: empty model response.").strip()
