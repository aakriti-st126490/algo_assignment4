def weighted_interval_scheduling():
    jobs = [
        ("J1", 1, 4, 5),
        ("J2", 3, 5, 2),
        ("J3", 0, 6, 8),
        ("J4", 4, 7, 6),
        ("J5", 3, 8, 7)
    ]

    # Step 1: sort by finish time
    jobs.sort(key=lambda x: x[2])

    n = len(jobs)

    # Step 2: compute p(j)
    p = [0] * n
    for j in range(n):
        p[j] = -1
        for i in range(j-1, -1, -1):
            if jobs[i][2] <= jobs[j][1]:
                p[j] = i
                break

    # Step 3: DP table
    dp = [0] * n

    for j in range(n):
        include = jobs[j][3]
        if p[j] != -1:
            include += dp[p[j]]

        exclude = dp[j-1] if j > 0 else 0

        dp[j] = max(include, exclude)

    # Step 4: reconstruction
    selected = []

    def reconstruct(j):
        if j < 0:
            return

        include = jobs[j][3]
        if p[j] != -1:
            include += dp[p[j]]

        exclude = dp[j-1] if j > 0 else 0

        if include > exclude:
            selected.append(jobs[j])
            reconstruct(p[j])
        else:
            reconstruct(j-1)

    reconstruct(n-1)

    selected.reverse()

    return dp[-1], selected, dp


# Run
max_reward, selected_jobs, dp_table = weighted_interval_scheduling()

print("Max Reward:", max_reward)

print("\nSelected Jobs:")
for job in selected_jobs:
    print(job)

print("\nDP Table:", dp_table)