import joblib
import pandas as pd
from config import Config

MODEL_PATH = Config.MODEL_PATH
FEATURE_NAMES = ["temperature", "motor_current", "voltage", "vibration", "rpm", "oil_pressure"]

def load_model(model_path=MODEL_PATH):
    model_path = str(model_path)
    try:
        return joblib.load(model_path)
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"Model file was not found: {model_path}. Run create_dataset.py and train_model.py first.") from exc

def create_machine_input(temperature, motor_current, voltage, vibration, rpm, oil_pressure):
    return pd.DataFrame([{
        "temperature": temperature,
        "motor_current": motor_current,
        "voltage": voltage,
        "vibration": vibration,
        "rpm": rpm,
        "oil_pressure": oil_pressure,
    }], columns=FEATURE_NAMES)

def predict_machine_status(model, machine_df):
    prediction = int(model.predict(machine_df)[0])
    result = {"prediction": prediction, "status": "Failure Risk" if prediction == 1 else "Healthy"}
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(machine_df)[0]
        result["healthy_probability"] = float(probabilities[0])
        result["failure_probability"] = float(probabilities[1])
    return result

if __name__ == "__main__":
    model = load_model()
    sample = create_machine_input(96, 22, 211, 4.1, 1350, 3.3)
    print(predict_machine_status(model, sample))
