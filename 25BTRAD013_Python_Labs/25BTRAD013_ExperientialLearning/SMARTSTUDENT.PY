
# Smart Farm Irrigation Scheduling
# Algorithms: FCFS and Round Robin
# Time Quantum = 3

zones = {
    "Zone 1": 6,
    "Zone 2": 4,
    "Zone 3": 8,
    "Zone 4": 3,
    "Zone 5": 5
}

TIME_QUANTUM = 3


# FCFS Scheduling
def fcfs():
    print("\n========== FCFS SCHEDULING ==========")

    current_time = 0
    total_waiting = 0
    total_turnaround = 0
    total_response = 0

    for zone, burst in zones.items():

        arrival = 0
        start = current_time
        response = start - arrival

        current_time += burst
        turnaround = current_time - arrival
        waiting = turnaround - burst

        total_waiting += waiting
        total_turnaround += turnaround
        total_response += response

        print(f"\n{zone}")
        print("Water Requirement:", burst)
        print("Waiting Time:", waiting)
        print("Turnaround Time:", turnaround)
        print("Response Time:", response)

    n = len(zones)

    print("\nAverage Waiting Time:", total_waiting / n)
    print("Average Turnaround Time:", total_turnaround / n)
    print("Average Response Time:", total_response / n)


# Round Robin Scheduling
def round_robin():
    print("\n========== ROUND ROBIN SCHEDULING ==========")

    remaining = zones.copy()
    first_response = {}
    completion = {}
    current_time = 0

    while remaining:

        for zone in list(remaining.keys()):

            if zone not in first_response:
                first_response[zone] = current_time

            execution = min(
                TIME_QUANTUM, remaining[zone]
            )

            print(
                f"{zone} receives water for "
                f"{execution} units"
            )

            current_time += execution
            remaining[zone] -= execution

            if remaining[zone] == 0:
                completion[zone] = current_time
                del remaining[zone]

    total_waiting = 0
    total_turnaround = 0
    total_response = 0

    print("\n---------- PERFORMANCE ----------")

    for zone, burst in zones.items():

        turnaround = completion[zone]
        waiting = turnaround - burst
        response = first_response[zone]

        total_waiting += waiting
        total_turnaround += turnaround
        total_response += response

        print(f"\n{zone}")
        print("Waiting Time:", waiting)
        print("Turnaround Time:", turnaround)
        print("Response Time:", response)

    n = len(zones)

    print("\nAverage Waiting Time:", total_waiting / n)
    print("Average Turnaround Time:", total_turnaround / n)
    print("Average Response Time:", total_response / n)


# Main Program
print("SMART FARM IRRIGATION SYSTEM")

print("\nIrrigation Requirements:")
for zone, water in zones.items():
    print(zone, ":", water, "units")

fcfs()
round_robin()
