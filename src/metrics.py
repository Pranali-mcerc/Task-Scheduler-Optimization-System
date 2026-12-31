def calculate_kpis(plan, tasks, resources):

    task_map = {
        task["task_id"]: task
        for task in tasks
    }

    resource_map = {
        resource["res_id"]: resource
        for resource in resources
    }

    total_tasks = len(plan)

    if total_tasks == 0:
        return {
            "total_tasks": 0,
            "on_time_pct": 0,
            "late_tasks": 0,
            "on_time_tasks": 0,
            "total_lateness_h": 0,
            "average_duration_h": 0,
            "utilization_h": {},
            "utilization_pct": {}
        }

    on_time = 0
    late_tasks = 0
    total_lateness = 0
    total_duration = 0

    utilization = {
        rid: 0
        for rid in resource_map
    }

    for item in plan:

        task = task_map[item["task_id"]]

        duration = item["end"] - item["start"]

        lateness = max(
            0,
            item["end"] - task["ddl"]
        )

        total_duration += duration
        total_lateness += lateness

        if lateness == 0:
            on_time += 1
        else:
            late_tasks += 1

        utilization[item["res_id"]] += duration

    utilization_pct = {}

    for rid, hours in utilization.items():

        resource = resource_map[rid]

        daily_capacity = resource["max_per_day"]

        utilization_pct[rid] = round(
            min(100, hours / daily_capacity * 100),
            2
        )

    return {
        "total_tasks": total_tasks,
        "on_time_tasks": on_time,
        "late_tasks": late_tasks,

        "on_time_pct": round(
            (on_time / total_tasks) * 100, 2
        ),

        "total_lateness_h": total_lateness,

        "average_duration_h": round(
            total_duration / total_tasks, 2
        ),

        "utilization_h": utilization,

        "utilization_pct": utilization_pct
    }


def compare_schedulers(
    greedy_plan,
    optimized_plan,
    tasks,
    resources
):

    greedy_kpis = calculate_kpis(
        greedy_plan, tasks, resources
    )

    optimized_kpis = calculate_kpis(
        optimized_plan, tasks, resources
    )

    return {
        "Greedy": greedy_kpis,
        "CP-SAT": optimized_kpis
    }