import pandas as pd
import matplotlib.pyplot as plt

# Load the data
data = pd.read_csv("traffic_data.csv")

# Plot total traffic load
plt.figure(figsize=(10, 5))
plt.plot(data["step"], data["total_vehicles"], label="Total Vehicles", linewidth=2)
plt.xlabel("Simulation Step")
plt.ylabel("Number of Vehicles")
plt.title("Traffic Load Over Time")
plt.legend()
plt.grid(True)
plt.show()

# Plot average speed
plt.figure(figsize=(10, 5))
plt.plot(data["step"], data["avg_speed"], color="orange", label="Average Speed (m/s)", linewidth=2)
plt.xlabel("Simulation Step")
plt.ylabel("Average Speed (m/s)")
plt.title("Average Speed Over Time")
plt.legend()
plt.grid(True)
plt.show()
