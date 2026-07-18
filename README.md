# Smart Predictive Maintenance Assistant

An end-to-end predictive maintenance system that combines machine-learning failure prediction, a Flask REST API, SQLite history storage, rule-based maintenance recommendations, ChromaDB retrieval, and Google Gemini-generated technical reports.

![Swagger UI](docs/swagger-ui.png)

## Features

- Machine failure-risk prediction with scikit-learn
- Machine and prediction-history management with SQLite
- Rule-based health score, alerts, likely causes, and recommended actions
- RAG pipeline using ChromaDB maintenance documents
- Google Gemini report generation with the current `google-genai` SDK
- OpenAPI 3 specification and Swagger UI at `/docs`
- Rotating file and console logging
- Pytest test suite
- Docker and Docker Compose
- GitHub Actions continuous integration

## Architecture

```text
Sensor Data -> Flask API -> ML Model -> Risk Prediction
                         -> SQLite History
                         -> Maintenance Advisor
                         -> ChromaDB Retrieval -> Gemini Report
```

## Quick Start

```bash
python -m venv .venv
# Windows
.venv\\Scripts\\activate
# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt
copy .env.example .env   # Windows
# cp .env.example .env  # Linux/macOS
python bootstrap.py
python app.py
```

Open:

- API: `http://127.0.0.1:5000`
- Swagger: `http://127.0.0.1:5000/docs`

Add a valid `GEMINI_API_KEY` to `.env` to enable AI reports. The prediction API continues to work without it.

## Docker

```bash
copy .env.example .env
# Add GEMINI_API_KEY if needed
docker compose up --build
```

## Example

Create a machine:

```json
{
  "machine_code": "MOTOR-001",
  "machine_name": "Main Production Motor",
  "location": "Production Line A"
}
```

Prediction request:

```json
{
  "machine_code": "MOTOR-001",
  "temperature": 102,
  "motor_current": 27,
  "voltage": 198,
  "vibration": 5.4,
  "rpm": 1170,
  "oil_pressure": 2.2
}
```

## Tests

```bash
python bootstrap.py
pytest -q
```

## Project Structure

```text
app.py                    Flask REST API
predict_machine.py        Inference helpers
train_model.py            Model training and evaluation
maintenance_advisor.py    Rule-based maintenance advice
database.py               SQLite persistence
knowledge_base.py         ChromaDB knowledge initialization
rag_search.py             Semantic retrieval
rag_pipeline.py           RAG orchestration
llm_response.py           Gemini integration
openapi.yaml              API specification
tests/                    Automated tests
.github/workflows/        CI pipeline
```

## Important Note

The included dataset is synthetic and intentionally small for demonstration and portfolio purposes. A real industrial deployment requires validated sensor data, equipment-specific thresholds, drift monitoring, security controls, and domain-expert review.

## Author

Amir Pourrajab

## License

MIT
