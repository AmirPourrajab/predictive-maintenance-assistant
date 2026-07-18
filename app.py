import os
import sqlite3
import time
import uuid
from flask import Flask, Response, g, jsonify, request

from config import Config
from database import initialize_database, add_machine, get_machine_by_code, get_all_machines, save_prediction, get_prediction_history
from logging_config import configure_logging
from maintenance_advisor import generate_maintenance_advice
from predict_machine import FEATURE_NAMES, load_model, create_machine_input, predict_machine_status
from rag_pipeline import run_rag

app = Flask(__name__)
app.config.from_object(Config)
configure_logging(app)
initialize_database()
model = load_model(Config.MODEL_PATH)

@app.before_request
def before_request():
    g.request_id = str(uuid.uuid4())
    g.started_at = time.perf_counter()

@app.after_request
def after_request(response):
    duration = round((time.perf_counter() - g.started_at) * 1000, 2)
    response.headers["X-Request-ID"] = g.request_id
    app.logger.info("%s %s status=%s duration_ms=%s request_id=%s", request.method, request.path, response.status_code, duration, g.request_id)
    return response

SWAGGER_UI_HTML = """<!doctype html><html><head><meta charset='utf-8'><title>API Docs</title><link rel='stylesheet' href='https://unpkg.com/swagger-ui-dist@5/swagger-ui.css'></head><body><div id='swagger-ui'></div><script src='https://unpkg.com/swagger-ui-dist@5/swagger-ui-bundle.js'></script><script>SwaggerUIBundle({url:'/openapi.yaml',dom_id:'#swagger-ui',deepLinking:true,filter:true,tryItOutEnabled:true});</script></body></html>"""

@app.get("/docs")
def docs(): return Response(SWAGGER_UI_HTML, mimetype="text/html")

@app.get("/openapi.yaml")
def spec():
    return Response((Config.BASE_DIR if hasattr(Config, 'BASE_DIR') else __import__('pathlib').Path(__file__).parent).joinpath('openapi.yaml').read_text(encoding='utf-8'), mimetype='application/yaml')

@app.get("/")
def home():
    return jsonify({"message":"Predictive Maintenance API","status":"running","documentation":"/docs"})

@app.get("/health")
def health():
    return jsonify({"status":"healthy","model_loaded":model is not None,"database_initialized":True})

@app.post("/machines")
def create_machine():
    data = request.get_json(silent=True)
    if not isinstance(data, dict): return jsonify({"error":"Request body must be a JSON object."}), 400
    missing = [f for f in ("machine_code","machine_name") if not str(data.get(f, "")).strip()]
    if missing: return jsonify({"error":"Required fields are missing.","missing_fields":missing}), 400
    code, name = str(data["machine_code"]).strip().upper(), str(data["machine_name"]).strip()
    location = str(data.get("location", "")).strip() or None
    try: machine_id = add_machine(code, name, location)
    except sqlite3.IntegrityError: return jsonify({"error":"Machine code already exists.","machine_code":code}), 409
    return jsonify({"message":"Machine created successfully.","machine_id":machine_id,"machine":get_machine_by_code(code)}), 201

@app.get("/machines")
def machines():
    items = get_all_machines(); return jsonify({"count":len(items),"machines":items})

def validate_sensor_values(values):
    ranges={"temperature":(0,200),"motor_current":(0,100),"voltage":(0,500),"vibration":(0,20),"rpm":(0,10000),"oil_pressure":(0,20)}
    for key,value in values.items():
        lo,hi=ranges[key]
        if not lo <= value <= hi: return f"{key} must be between {lo} and {hi}."
    return None

@app.post("/predict")
def predict():
    data=request.get_json(silent=True)
    if not isinstance(data,dict): return jsonify({"error":"Request body must be a JSON object."}),400
    missing=[f for f in ["machine_code",*FEATURE_NAMES] if f not in data]
    if missing: return jsonify({"error":"Required fields are missing.","missing_fields":missing}),400
    code=str(data["machine_code"]).strip().upper(); machine=get_machine_by_code(code)
    if machine is None: return jsonify({"error":"Machine was not found.","machine_code":code}),404
    try: values={f:float(data[f]) for f in FEATURE_NAMES}
    except (TypeError,ValueError): return jsonify({"error":"All sensor values must be numeric."}),400
    error=validate_sensor_values(values)
    if error: return jsonify({"error":error}),400
    frame=create_machine_input(**values); result=predict_machine_status(model,frame)
    advice=generate_maintenance_advice(values,result)
    try: ai_report=run_rag(values,result)
    except Exception as exc:
        app.logger.exception("AI report generation failed")
        ai_report=f"AI report unavailable: {type(exc).__name__}."
    records=save_prediction(machine["id"],values,result)
    return jsonify({"machine":machine,"input":values,"result":result,"maintenance_advice":advice,"ai_report":ai_report,"database_records":records})

@app.get("/history")
def history():
    code=request.args.get("machine_code"); code=code.strip().upper() if code else None
    try: limit=int(request.args.get("limit","20"))
    except ValueError: return jsonify({"error":"limit must be an integer."}),400
    if not 1<=limit<=100: return jsonify({"error":"limit must be between 1 and 100."}),400
    if code and get_machine_by_code(code) is None: return jsonify({"error":"Machine was not found.","machine_code":code}),404
    rows=get_prediction_history(code,limit); return jsonify({"machine_code":code,"count":len(rows),"history":rows})

@app.get("/machines/<machine_code>/history")
def machine_history(machine_code):
    code=machine_code.strip().upper()
    if get_machine_by_code(code) is None: return jsonify({"error":"Machine was not found.","machine_code":code}),404
    try: limit=int(request.args.get("limit","20"))
    except ValueError: return jsonify({"error":"limit must be an integer."}),400
    if not 1<=limit<=100: return jsonify({"error":"limit must be between 1 and 100."}),400
    rows=get_prediction_history(code,limit); return jsonify({"machine":get_machine_by_code(code),"count":len(rows),"history":rows})

@app.errorhandler(404)
def not_found(_): return jsonify({"error":"Endpoint not found."}),404
@app.errorhandler(405)
def not_allowed(_): return jsonify({"error":"HTTP method not allowed."}),405

if __name__ == "__main__": app.run(host="127.0.0.1",port=5000,debug=Config.DEBUG)
