import sqlite3
from config import Config

DATABASE_PATH = Config.DATABASE_PATH

def get_connection():
    connection = sqlite3.connect(str(DATABASE_PATH))
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def initialize_database():
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with get_connection() as connection:
        connection.executescript("""
        CREATE TABLE IF NOT EXISTS machines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            machine_code TEXT NOT NULL UNIQUE,
            machine_name TEXT NOT NULL,
            location TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS sensor_readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            machine_id INTEGER NOT NULL,
            temperature REAL NOT NULL,
            motor_current REAL NOT NULL,
            voltage REAL NOT NULL,
            vibration REAL NOT NULL,
            rpm REAL NOT NULL,
            oil_pressure REAL NOT NULL,
            recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (machine_id) REFERENCES machines(id) ON DELETE CASCADE
        );
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reading_id INTEGER NOT NULL UNIQUE,
            prediction INTEGER NOT NULL,
            status TEXT NOT NULL,
            healthy_probability REAL,
            failure_probability REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (reading_id) REFERENCES sensor_readings(id) ON DELETE CASCADE
        );
        """)

def add_machine(machine_code, machine_name, location=None):
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO machines (machine_code, machine_name, location) VALUES (?, ?, ?)",
            (machine_code, machine_name, location),
        )
        return cursor.lastrowid

def get_machine_by_code(machine_code):
    with get_connection() as connection:
        row = connection.execute(
            "SELECT id, machine_code, machine_name, location, created_at FROM machines WHERE machine_code = ?",
            (machine_code,),
        ).fetchone()
    return dict(row) if row else None

def get_all_machines():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT id, machine_code, machine_name, location, created_at FROM machines ORDER BY created_at DESC"
        ).fetchall()
    return [dict(row) for row in rows]

def save_prediction(machine_id, sensor_values, prediction_result):
    with get_connection() as connection:
        cursor = connection.execute(
            """INSERT INTO sensor_readings
            (machine_id, temperature, motor_current, voltage, vibration, rpm, oil_pressure)
            VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (machine_id, sensor_values["temperature"], sensor_values["motor_current"], sensor_values["voltage"],
             sensor_values["vibration"], sensor_values["rpm"], sensor_values["oil_pressure"]),
        )
        reading_id = cursor.lastrowid
        cursor = connection.execute(
            """INSERT INTO predictions
            (reading_id, prediction, status, healthy_probability, failure_probability)
            VALUES (?, ?, ?, ?, ?)""",
            (reading_id, prediction_result["prediction"], prediction_result["status"],
             prediction_result.get("healthy_probability"), prediction_result.get("failure_probability")),
        )
        return {"reading_id": reading_id, "prediction_id": cursor.lastrowid}

def get_prediction_history(machine_code=None, limit=20):
    query = """
    SELECT predictions.id AS prediction_id, machines.machine_code, machines.machine_name, machines.location,
           sensor_readings.temperature, sensor_readings.motor_current, sensor_readings.voltage,
           sensor_readings.vibration, sensor_readings.rpm, sensor_readings.oil_pressure,
           predictions.prediction, predictions.status, predictions.healthy_probability,
           predictions.failure_probability, predictions.created_at
    FROM predictions
    JOIN sensor_readings ON predictions.reading_id = sensor_readings.id
    JOIN machines ON sensor_readings.machine_id = machines.id
    """
    params = []
    if machine_code:
        query += " WHERE machines.machine_code = ?"
        params.append(machine_code)
    query += " ORDER BY predictions.created_at DESC LIMIT ?"
    params.append(limit)
    with get_connection() as connection:
        rows = connection.execute(query, params).fetchall()
    return [dict(row) for row in rows]
