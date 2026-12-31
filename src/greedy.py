import csv
from collections import defaultdict, deque


def load_tasks(path="data/tasks.csv"):
    tasks = []

    with open(path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            dependencies = [
                d.strip()
                for d in (row["depends_on"] or "").split("|")
                if d.strip()
            ]

            tasks.append({
                "task_id": row["task_id"],
                "dur": int(row["duration_h"]),
                "ddl": int(row["deadline_h"]),
                "prio": int(row["priority"]),
                "skill": row["skill"].strip(),
                "deps": dependencies
            })

    return tasks


def load_resources(path="data/resources.csv"):
    resources = []

    with open(path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            resources.append({
                "res_id": row["res_id"],
                "skills": set(
                    s.strip()
                    for s in row["skills"].split("|")
                    if s.strip()
                ),
                "start": int(row["shift_start_h"]),
                "end": int(row["shift_end_h"]),
                "max_per_day": int(row["max_hours_per_day"])
            })

    return resources


def topological_sort(tasks):

    lookup = {t["task_id"]: t for t in tasks}

    if len(lookup) != len(tasks):
        raise ValueError("Duplicate task IDs found.")

    indegree = defaultdict(int)
    children = defaultdict(list)

    for task in tasks:
        for dep in task["deps"]:

            if dep not in lookup:
                raise ValueError(
                    f"Unknown dependency {dep} in {task['task_id']}"
                )

            indegree[task["task_id"]] += 1
            children[dep].append(task["task_id"])

    queue = deque(
        t["task_id"]
        for t in tasks
        if indegree[t["task_id"]] == 0
    )

    order = []

    while queue:

        candidates = sorted(
            queue,
            key=lambda tid: (
                -lookup[tid]["prio"],
                lookup[tid]["ddl"]
            )
        )

        current = candidates[0]
        queue.remove(current)

        order.append(current)

        for child in children[current]:
            indegree[child] -= 1

            if indegree[child] == 0:
                queue.append(child)

    if len(order) != len(tasks):
        raise ValueError("Circular task dependencies detected.")

    return order


def find_slot(resource, duration, earliest, busy, horizon):

    if duration <= 0:
        return None

    if resource["start"] >= resource["end"]:
        return None

    if duration > resource["max_per_day"]:
        return None

    for day in range(horizon // 24 + 1):

        window_start = day * 24 + resource["start"]

        window_end = min(
            day * 24 + resource["end"],
            window_start + resource["max_per_day"]
        )

        candidate = max(earliest, window_start)

        if candidate + duration > window_end:
            continue

        intervals = sorted(
            busy,
            key=lambda x: x["start"]
        )

        for interval in intervals:

            if interval["end"] <= candidate:
                continue

            if interval["start"] >= candidate + duration:
                break

            candidate = interval["end"]

        if candidate + duration <= window_end:
            return candidate

    return None


def greedy_schedule(tasks, resources, horizon=72):

    if not tasks:
        return []

    if not resources:
        raise ValueError("No resources available.")

    order = topological_sort(tasks)

    lookup = {
        task["task_id"]: task
        for task in tasks
    }

    busy = defaultdict(list)
    earliest_end = {}

    plan = []

    for task_id in order:

        task = lookup[task_id]

        dependency_end = max(
            [earliest_end[d] for d in task["deps"]] or [0]
        )

        best = None

        for resource in resources:

            if task["skill"] not in resource["skills"]:
                continue

            start = find_slot(
                resource,
                task["dur"],
                dependency_end,
                busy[resource["res_id"]],
                horizon
            )

            if start is None:
                continue

            end = start + task["dur"]

            lateness = max(0, end - task["ddl"])

            score = (
                lateness * 100 - task["prio"] * 10,
                start,
                resource["res_id"]
            )

            if best is None or score < best[0]:
                best = (score, resource, start, end)

        if best is None:
            raise ValueError(
                f"No feasible slot found for task {task_id}"
            )

        _, resource, start, end = best

        rid = resource["res_id"]

        plan.append({
            "task_id": task_id,
            "res_id": rid,
            "start": start,
            "end": end
        })

        busy[rid].append({
            "start": start,
            "end": end
        })

        earliest_end[task_id] = end

    return sorted(plan, key=lambda x: x["start"])