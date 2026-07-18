from pathlib import Path
import subprocess, sys
from config import Config

if not Path("machine_sensor_data.csv").exists(): subprocess.run([sys.executable,"create_dataset.py"],check=True)
if not Config.MODEL_PATH.exists(): subprocess.run([sys.executable,"train_model.py"],check=True)
subprocess.run([sys.executable,"knowledge_base.py"],check=True)
print("Project initialized successfully.")
