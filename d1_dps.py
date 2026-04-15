def greedy_interval_scheduling():
    jobs = [
        ("J1", 1, 4),
        ("J2", 3, 5),
        ("J3", 0, 6),
        ("J4", 4, 7),
        ("J5", 3, 8)
    ]

    # Step 1: sort by finish time
    jobs.sort(key=lambda x: x[2])

    selected = []
    last_finish = -1

    for job_id, start, finish in jobs:
        if start >= last_finish:
            selected.append((job_id, start, finish))
            last_finish = finish

    return selected


# Run
result = greedy_interval_scheduling()

print("Selected Jobs:")
for job in result:
    print(job)

print("\nTotal jobs selected:", len(result))