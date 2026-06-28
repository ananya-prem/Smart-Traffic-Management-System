def emergency_override(signals):

    lane = int(input("Emergency Lane (1-4): "))

    print("\n🚑 Emergency Vehicle Detected\n")

    for i, signal in enumerate(signals):

        if i == lane - 1:
            signal.green_time = 60
        else:
            signal.green_time = 5