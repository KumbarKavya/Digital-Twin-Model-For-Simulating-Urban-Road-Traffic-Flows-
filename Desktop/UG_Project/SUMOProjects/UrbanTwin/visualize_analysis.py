import pandas as pd
import matplotlib.pyplot as plt

# Load the traffic data CSV
data = pd.read_csv("traffic_data.csv")

# Extract columns
steps = data["step"]
total_vehicles = data["total_vehicles"]
avg_speed = data["avg_speed"]

# Create a figure with 2 plots (stacked)
plt.figure(figsize=(10, 8))

# --- Plot 1: Total Vehicles vs Time ---
plt.subplot(2, 1, 1)
plt.plot(steps, total_vehicles, color="blue", linewidth=2, label="Total Vehicles")
plt.title("Traffic Load Over Time")
plt.xlabel("Simulation Time (s)")
plt.ylabel("Number of Vehicles")
plt.legend()
plt.grid(True)

# --- Plot 2: Average Speed vs Time ---
plt.subplot(2, 1, 2)
plt.plot(steps, avg_speed, color="green", linewidth=2, label="Average Speed")
plt.title("Average Speed Over Time")
plt.xlabel("Simulation Time (s)")
plt.ylabel("Speed (m/s)")
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
