from traffic import TrafficSignal
from emergency import emergency_override
from utils import separator

signals = [
    TrafficSignal("North"),
    TrafficSignal("South"),
    TrafficSignal("East"),
    TrafficSignal("West")
]

separator()
print("SMART TRAFFIC MANAGEMENT SYSTEM")
separator()

for signal in signals:
    signal.calculate_time()

print("\nCurrent Traffic Status\n")

for signal in signals:
    signal.display()

choice = input("Emergency Vehicle? (y/n): ")

if choice.lower() == "y":
    emergency_override(signals)

    separator()
    print("UPDATED SIGNAL TIMINGS")
    separator()

    for signal in signals:
        signal.display()

print("Traffic Simulation Complete.")