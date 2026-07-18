from maintenance_advisor import generate_maintenance_advice

def test_critical_risk_advice():
    sensors={"temperature":102,"motor_current":27,"voltage":198,"vibration":5.4,"rpm":1170,"oil_pressure":2.2}
    prediction={"prediction":1,"failure_probability":0.92}
    result=generate_maintenance_advice(sensors,prediction)
    assert result["risk_level"]=="Critical"
    assert result["health_score"]==8.0
    assert result["recommended_actions"]
