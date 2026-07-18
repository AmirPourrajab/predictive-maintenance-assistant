import os

import pandas as pd
import matplotlib.pyplot as plt


os.makedirs("outputs",exist_ok=True)

df = pd.read_csv("machine_sensor_data.csv")

print("=" * 70)
print("Dataset Preview")
print("=" * 70)

print(df.head())


print("\n" + "=" * 70)
print("Dataset Information")
print("=" * 70)

df.info()


print("\n" + "=" * 70)
print("Dataset Shape")
print("=" * 70)

print(df.shape)


print("\n" + "=" * 70)
print("Missing Values")
print("=" * 70)

print(df.isnull().sum())


print("\n" + "=" * 70)
print("Failure Counts")
print("=" * 70)

print(df["failure"].value_counts())


print("\n" + "=" * 70)
print("Statistical Summary")
print("=" * 70)

print(df.describe())


print("\n" + "=" * 70)
print("Average Sensor Values by Machine Status")
print("=" * 70)

grouped_data = df.groupby("failure").mean()

print(grouped_data)


plt.figure(figsize=(8, 5))

plt.scatter(
    df["temperature"],
    df["vibration"],
    c=df["failure"]
)

plt.xlabel("Temperature")
plt.ylabel("Vibration")
plt.title("Temperature vs Vibration")

plt.savefig(
    "outputs/temperature_vs_vibration.png",
    bbox_inches="tight"
)

plt.close()


plt.figure(figsize=(8, 5))

plt.scatter(
    df["motor_current"],
    df["rpm"],
    c=df["failure"]
)

plt.xlabel("Motor Current")
plt.ylabel("RPM")
plt.title("Motor Current vs RPM")

plt.savefig(
    "outputs/motor_current_vs_rpm.png",
    bbox_inches="tight"
)

plt.close()


plt.figure(figsize=(8, 5))

plt.scatter(
    df["temperature"],
    df["oil_pressure"],
    c=df["failure"]
)

plt.xlabel("Temperature")
plt.ylabel("Oil Pressure")
plt.title("Temperature vs Oil Pressure")


plt.savefig(
    "outputs/temperature_vs_oil_pressure.png",
    bbox_inches="tight"
)

plt.close()


print("\nCharts saved inside the outputs folder.")

