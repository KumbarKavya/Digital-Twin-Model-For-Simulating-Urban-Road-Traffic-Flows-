import pandas as pd
import matplotlib.pyplot as plt

# Load simulation data
data = pd.read_csv("traffic_data.csv")

# Convert step to time (optional, e.g., 1 step = 1 second)
data["time"] = data["step"]

# 1️⃣ Plot total vehicles over time
plt.figure(figsize=(10, 5))
plt.plot(data["time"], data["total_vehicles"], color="blue", linewidth=2, label="Total Vehicles")
plt.title("Traffic Load Over Time")
plt.xlabel("Simulation Time (s)")
plt.ylabel("Number of Vehicles")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# 2️⃣ Plot average speed over time
plt.figure(figsize=(10, 5))
plt.plot(data["time"], data["avg_speed"], color="orange", linewidth=2, label="Average Speed (m/s)")
plt.title("Average Speed Over Time")
plt.xlabel("Simulation Time (s)")
plt.ylabel("Speed (m/s)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# 3️⃣ Optional: Directional vehicle count comparison
plt.figure(figsize=(10, 5))
plt.plot(data["time"], data["E1"], label="E1 (East)", linestyle="--")
plt.plot(data["time"], data["E2"], label="E2 (West)", linestyle="--")
plt.plot(data["time"], data["E3"], label="E3 (South)", linestyle="--")
plt.plot(data["time"], data["E4"], label="E4 (North)", linestyle="--")
plt.title("Traffic Flow per Direction")
plt.xlabel("Simulation Time (s)")
plt.ylabel("Number of Vehicles per Edge")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
