import traci
import os
import time

WORK_DIR = r"C:\Users\ADMIN\Documents\SUMOProjects\UrbanTwin"
SUMO_CFG = "junction.sumocfg"

os.chdir(WORK_DIR)
sumoCmd = ["sumo-gui", "-c", SUMO_CFG, "--start"]

print("🚦 Starting SUMO simulation...")
traci.start(sumoCmd)
print("✅ SUMO connected successfully.")

step = 0

while traci.simulation.getMinExpectedNumber() > 0:
    traci.simulationStep()

    # ---------- Traffic Data ----------
    e1 = traci.edge.getLastStepVehicleNumber("E1")
    e2 = traci.edge.getLastStepVehicleNumber("E2")
    e3 = traci.edge.getLastStepVehicleNumber("E3")
    e4 = traci.edge.getLastStepVehicleNumber("E4")
    total = e1 + e2 + e3 + e4

    avg_speed = traci.edge.getLastStepMeanSpeed("E1")

    # ---------- Ambulance Detection ----------
    ambulance_present = any("ambulance" in vid for vid in traci.vehicle.getIDList())

    if ambulance_present:
        traci.trafficlight.setPhase("J1", 2)  # give straight GREEN
        ambulance_status = "PriorityGreen"
    else:
        ambulance_status = "None"

    print(f"Step {step} | E1:{e1} E2:{e2} E3:{e3} E4:{e4} | "
          f"Total:{total} | AvgSpeed:{avg_speed:.2f} m/s | "
          f"Ambulance:{ambulance_present} | PhaseSet:{ambulance_status}")

    step += 1
    time.sleep(0.05)

traci.close()
print("🏁 Simulation complete.")
