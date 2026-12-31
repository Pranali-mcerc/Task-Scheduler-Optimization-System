from ortools.sat.python import cp_model


def solve_cpsat(
    tasks,
    resources,
    horizon=72,
    objective="lateness",
    time_limit=10
):

    if not tasks:
        return "OPTIMAL", []

    if not resources:
        raise ValueError("No resources available.")

    model = cp_model.CpModel()

    task_map = {t["task_id"]: t for t in tasks}
    resource_map = {r["res_id"]: r for r in resources}

    if len(task_map) != len(tasks):
        raise ValueError("Duplicate task IDs.")

    # Validate dependencies
    for task in tasks:
        for dep in task["deps"]:
            if dep not in task_map:
                raise ValueError(
                    f"Unknown dependency: {dep}"
                )

    # Decision variables
    starts = {}
    ends = {}
    intervals = {}

    for task in tasks:

        tid = task["task_id"]
        duration = task["dur"]

        if duration <= 0:
            raise ValueError(f"Invalid duration for {tid}")

        starts[tid] = model.NewIntVar(
            0, horizon, f"start_{tid}"
        )

        ends[tid] = model.NewIntVar(
            0, horizon, f"end_{tid}"
        )

        model.Add(
            ends[tid] == starts[tid] + duration
        )

    # Resource assignment variables
    assignments = {}

    # Optional intervals grouped by resource and day
    resource_day_intervals = {}

    for rid in resource_map:

        resource = resource_map[rid]

        if not (0 <= resource["start"] < resource["end"] <= 24):
            raise ValueError(
                f"Invalid shift for resource {rid}"
            )

        if resource["max_per_day"] <= 0:
            raise ValueError(
                f"Invalid daily capacity for {rid}"
            )

        for day in range(horizon // 24 + 1):

            key = (rid, day)
            resource_day_intervals[key] = []

    # Create feasible assignment options
    for task in tasks:

        tid = task["task_id"]
        duration = task["dur"]
        skill = task["skill"]

        options = []

        for rid, resource in resource_map.items():

            if skill not in resource["skills"]:
                continue

            if duration > resource["max_per_day"]:
                continue

            for day in range(horizon // 24 + 1):

                shift_start = day * 24 + resource["start"]
                shift_end = min(
                    day * 24 + resource["end"],
                    shift_start + resource["max_per_day"]
                )

                if shift_start + duration > shift_end:
                    continue

                key = (tid, rid, day)

                assigned = model.NewBoolVar(
                    f"assign_{tid}_{rid}_{day}"
                )

                assignments[key] = assigned
                options.append(assigned)

                model.Add(
                    starts[tid] >= shift_start
                ).OnlyEnforceIf(assigned)

                model.Add(
                    ends[tid] <= shift_end
                ).OnlyEnforceIf(assigned)

                interval = model.NewOptionalIntervalVar(
                    starts[tid],
                    duration,
                    ends[tid],
                    assigned,
                    f"interval_{tid}_{rid}_{day}"
                )

                resource_day_intervals[(rid, day)].append(
                    interval
                )

        if not options:
            raise ValueError(
                f"No compatible resource for task {tid}"
            )

        # Each task gets exactly one resource and day
        model.AddExactlyOne(options)

    # No overlapping tasks for the same resource
    for key, task_intervals in resource_day_intervals.items():

        if task_intervals:
            model.AddNoOverlap(task_intervals)

    # Daily resource capacity
    for rid, resource in resource_map.items():

        for day in range(horizon // 24 + 1):

            daily_assignments = []

            for task in tasks:

                tid = task["task_id"]
                key = (tid, rid, day)

                if key in assignments:

                    daily_assignments.append(
                        task["dur"] * assignments[key]
                    )

            if daily_assignments:
                model.Add(
                    sum(daily_assignments)
                    <= resource["max_per_day"]
                )

    # Task dependencies
    for task in tasks:

        tid = task["task_id"]

        for dependency in task["deps"]:

            model.Add(
                starts[tid] >= ends[dependency]
            )

    # Lateness variables
    lateness = {}

    for task in tasks:

        tid = task["task_id"]

        lateness[tid] = model.NewIntVar(
            0, horizon, f"lateness_{tid}"
        )

        model.Add(
            lateness[tid] >= ends[tid] - task["ddl"]
        )

    # Makespan
    makespan = model.NewIntVar(
        0, horizon, "makespan"
    )

    model.AddMaxEquality(
        makespan,
        list(ends.values())
    )

    # Objective functions
    if objective == "lateness":

        model.Minimize(
            sum(
                (6 - task["prio"]) * 10
                * lateness[task["task_id"]]
                for task in tasks
            )
        )

    elif objective == "makespan":

        model.Minimize(makespan)

    elif objective == "hybrid":

        model.Minimize(
            10 * sum(lateness.values()) + makespan
        )

    else:
        raise ValueError("Invalid objective.")

    # Solver configuration
    solver = cp_model.CpSolver()

    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_search_workers = 8

    status = solver.Solve(model)

    if status not in (
        cp_model.OPTIMAL,
        cp_model.FEASIBLE
    ):
        raise RuntimeError(
            f"No feasible schedule found. "
            f"Solver status: {solver.StatusName(status)}"
        )

    # Extract optimized schedule
    plan = []

    for task in tasks:

        tid = task["task_id"]

        selected_resource = None

        for (task_id, rid, day), variable in assignments.items():

            if task_id == tid and solver.Value(variable) == 1:
                selected_resource = rid
                break

        if selected_resource is None:
            raise RuntimeError(
                f"Resource assignment missing for {tid}"
            )

        plan.append({
            "task_id": tid,
            "res_id": selected_resource,
            "start": solver.Value(starts[tid]),
            "end": solver.Value(ends[tid])
        })

    plan.sort(key=lambda x: x["start"])

    return solver.StatusName(status), plan