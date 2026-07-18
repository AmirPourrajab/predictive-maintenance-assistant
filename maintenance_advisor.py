def determine_risk_level(failure_probability):
    if failure_probability >= 0.85:
        return "Critical"

    if failure_probability >= 0.65:
        return "High"

    if failure_probability >= 0.40:
        return "Medium"

    return "Low"


def analyze_temperature(temperature):
    alerts = []
    causes = []
    actions = []

    if temperature >= 100:
        alerts.append(
            "Temperature is critically high."
        )

        causes.extend(
            [
                "Cooling system failure",
                "Motor overload",
                "Bearing friction"
            ]
        )

        actions.extend(
            [
                "Inspect the cooling system immediately.",
                "Check motor load and operating current.",
                "Inspect bearings for excessive friction."
            ]
        )

    elif temperature >= 85:
        alerts.append(
            "Temperature is above the normal operating range."
        )

        causes.extend(
            [
                "Reduced cooling performance",
                "High mechanical load"
            ]
        )

        actions.extend(
            [
                "Check ventilation and cooling airflow.",
                "Monitor temperature more frequently."
            ]
        )

    return alerts, causes, actions


def analyze_motor_current(motor_current):
    alerts = []
    causes = []
    actions = []

    if motor_current >= 25:
        alerts.append(
            "Motor current is critically high."
        )

        causes.extend(
            [
                "Electrical overload",
                "Mechanical blockage",
                "Motor winding problem"
            ]
        )

        actions.extend(
            [
                "Inspect the motor load immediately.",
                "Check for mechanical blockage.",
                "Inspect electrical connections and windings."
            ]
        )

    elif motor_current >= 18:
        alerts.append(
            "Motor current is higher than normal."
        )

        causes.extend(
            [
                "Increased mechanical load",
                "Developing motor overload"
            ]
        )

        actions.extend(
            [
                "Compare current with the motor nameplate rating.",
                "Inspect the driven equipment."
            ]
        )

    return alerts, causes, actions


def analyze_voltage(voltage):
    alerts = []
    causes = []
    actions = []

    if voltage < 200:
        alerts.append(
            "Supply voltage is critically low."
        )

        causes.extend(
            [
                "Power supply problem",
                "Voltage drop",
                "Loose electrical connection"
            ]
        )

        actions.extend(
            [
                "Measure input voltage at the motor terminals.",
                "Inspect cables and electrical connections.",
                "Check the power distribution system."
            ]
        )

    elif voltage < 215:
        alerts.append(
            "Supply voltage is below the preferred range."
        )

        causes.extend(
            [
                "Moderate voltage drop",
                "Supply instability"
            ]
        )

        actions.extend(
            [
                "Monitor voltage stability.",
                "Inspect supply cables and connections."
            ]
        )

    elif voltage > 240:
        alerts.append(
            "Supply voltage is above the preferred range."
        )

        causes.extend(
            [
                "Voltage regulation problem",
                "Incorrect power supply setting"
            ]
        )

        actions.extend(
            [
                "Check voltage regulation equipment.",
                "Verify the electrical supply settings."
            ]
        )

    return alerts, causes, actions


def analyze_vibration(vibration):
    alerts = []
    causes = []
    actions = []

    if vibration >= 5:
        alerts.append(
            "Vibration is critically high."
        )

        causes.extend(
            [
                "Severe bearing wear",
                "Shaft misalignment",
                "Mechanical imbalance",
                "Loose machine components"
            ]
        )

        actions.extend(
            [
                "Inspect bearings immediately.",
                "Check shaft and coupling alignment.",
                "Inspect the rotor for imbalance.",
                "Check mounting bolts and machine foundation."
            ]
        )

    elif vibration >= 3:
        alerts.append(
            "Vibration is above the normal range."
        )

        causes.extend(
            [
                "Early bearing degradation",
                "Minor shaft misalignment",
                "Mechanical looseness"
            ]
        )

        actions.extend(
            [
                "Schedule a vibration inspection.",
                "Inspect bearing condition.",
                "Check coupling and mounting bolts."
            ]
        )

    return alerts, causes, actions


def analyze_rpm(rpm):
    alerts = []
    causes = []
    actions = []

    if rpm < 1200:
        alerts.append(
            "Machine speed is critically low."
        )

        causes.extend(
            [
                "Mechanical resistance",
                "Motor power loss",
                "Drive system problem"
            ]
        )

        actions.extend(
            [
                "Inspect the drive system immediately.",
                "Check for mechanical blockage.",
                "Compare actual speed with the rated speed."
            ]
        )

    elif rpm < 1400:
        alerts.append(
            "Machine speed is below the expected range."
        )

        causes.extend(
            [
                "Increased mechanical load",
                "Developing drive system problem"
            ]
        )

        actions.extend(
            [
                "Inspect the driven load.",
                "Monitor RPM trend."
            ]
        )

    return alerts, causes, actions


def analyze_oil_pressure(oil_pressure):
    alerts = []
    causes = []
    actions = []

    if oil_pressure < 2.5:
        alerts.append(
            "Oil pressure is critically low."
        )

        causes.extend(
            [
                "Low lubricant level",
                "Oil pump failure",
                "Lubrication line leakage",
                "Blocked oil filter"
            ]
        )

        actions.extend(
            [
                "Stop the machine if safe to do so.",
                "Check lubricant level immediately.",
                "Inspect the oil pump and lubrication lines.",
                "Inspect or replace the oil filter."
            ]
        )

    elif oil_pressure < 3.5:
        alerts.append(
            "Oil pressure is below the normal range."
        )

        causes.extend(
            [
                "Reduced oil pump performance",
                "Developing lubrication problem"
            ]
        )

        actions.extend(
            [
                "Inspect the lubrication system.",
                "Check oil level and oil quality.",
                "Monitor oil pressure closely."
            ]
        )

    return alerts, causes, actions


def remove_duplicates(items):
    return list(dict.fromkeys(items))


def calculate_health_score(failure_probability):
    health_score = round(
        (1 - failure_probability) * 100,
        2
    )

    return max(
        0,
        min(100, health_score)
    )


def generate_maintenance_advice(
    sensor_values,
    prediction_result
):
    failure_probability = prediction_result.get(
        "failure_probability"
    )

    if failure_probability is None:
        failure_probability = float(
            prediction_result["prediction"]
        )

    risk_level = determine_risk_level(
        failure_probability
    )

    health_score = calculate_health_score(
        failure_probability
    )

    alerts = []
    possible_causes = []
    recommended_actions = []

    analyzers = [
        (
            analyze_temperature,
            sensor_values["temperature"]
        ),
        (
            analyze_motor_current,
            sensor_values["motor_current"]
        ),
        (
            analyze_voltage,
            sensor_values["voltage"]
        ),
        (
            analyze_vibration,
            sensor_values["vibration"]
        ),
        (
            analyze_rpm,
            sensor_values["rpm"]
        ),
        (
            analyze_oil_pressure,
            sensor_values["oil_pressure"]
        )
    ]

    for analyzer, value in analyzers:
        new_alerts, new_causes, new_actions = (
            analyzer(value)
        )

        alerts.extend(new_alerts)
        possible_causes.extend(new_causes)
        recommended_actions.extend(new_actions)

    alerts = remove_duplicates(alerts)

    possible_causes = remove_duplicates(
        possible_causes
    )

    recommended_actions = remove_duplicates(
        recommended_actions
    )

    if risk_level == "Critical":
        priority = 1

        summary = (
            "Critical failure risk detected. "
            "Immediate inspection is required."
        )

        recommended_actions.insert(
            0,
            "Consider shutting down the machine safely."
        )

    elif risk_level == "High":
        priority = 2

        summary = (
            "High failure risk detected. "
            "Maintenance should be scheduled immediately."
        )

    elif risk_level == "Medium":
        priority = 3

        summary = (
            "Moderate abnormal behavior detected. "
            "The machine should be monitored closely."
        )

    else:
        priority = 4

        summary = (
            "The machine is operating with a low "
            "estimated failure risk."
        )

    if not alerts:
        alerts.append(
            "No sensor threshold alerts were detected."
        )

    if not possible_causes:
        possible_causes.append(
            "No obvious rule-based fault cause detected."
        )

    if not recommended_actions:
        recommended_actions.extend(
            [
                "Continue normal operation.",
                "Perform routine preventive maintenance."
            ]
        )

    return {
        "risk_level": risk_level,
        "priority": priority,
        "health_score": health_score,
        "summary": summary,
        "alerts": alerts,
        "possible_causes": possible_causes,
        "recommended_actions": (
            remove_duplicates(recommended_actions)
        )
    }


def main():
    sensor_values = {
        "temperature": 102,
        "motor_current": 27,
        "voltage": 198,
        "vibration": 5.4,
        "rpm": 1170,
        "oil_pressure": 2.2
    }

    prediction_result = {
        "prediction": 1,
        "status": "Failure Risk",
        "healthy_probability": 0.08,
        "failure_probability": 0.92
    }

    advice = generate_maintenance_advice(
        sensor_values,
        prediction_result
    )

    print("=" * 70)
    print("Maintenance Advisor Result")
    print("=" * 70)

    for key, value in advice.items():
        print(f"\n{key}:")
        print(value)


if __name__ == "__main__":
    main()