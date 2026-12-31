# Task Scheduler Optimization System

An intelligent task scheduling and resource optimization platform built using Python, Streamlit, and Google OR-Tools CP-SAT Solver.

This project compares Greedy Heuristic scheduling with constraint-based optimization to generate efficient schedules, improve resource allocation, and visualize scheduling performance.

## 🚀 Project Overview

The Task Scheduler Optimization System automates task allocation and scheduling by considering task duration, resource availability, and optimization objectives.

It provides two scheduling approaches:

- **Greedy Algorithm:** Generates schedules using a heuristic-based approach.
- **CP-SAT Solver:** Uses constraint programming to generate optimized schedules.

The application compares both approaches through an interactive dashboard.

## ✨ Key Features

- Automated task scheduling
- Greedy algorithm-based scheduling
- Google OR-Tools CP-SAT optimization
- Greedy vs CP-SAT comparison
- Multiple optimization objectives
- Interactive Gantt chart
- Resource utilization analysis
- Final optimized schedule
- Scheduling history using SQLite
- CSV data processing
- Downloadable scheduling results
- Interactive Streamlit dashboard

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive dashboard |
| Google OR-Tools | Optimization solver |
| Pandas | Data processing |
| Plotly | Data visualization |
| SQLite | Database management |
| Pytest | Testing |

## 📂 Project Structure

    Task-Scheduler-Optimization-System
    ├── app.py
    ├── data
    │   ├── tasks.csv
    │   └── resources.csv
    ├── src
    │   ├── __init__.py
    │   ├── greedy.py
    │   ├── cpsat_solver.py
    │   ├── metrics.py
    │   └── database.py
    ├── tests
    │   └── test_sched.py
    ├── assets
    │   ├── dashboard.png
    │   ├── optimization_results.png
    │   ├── gantt_chart.png
    │   ├── resource_utilization.png
    │   ├── final_optimization_results.png
    │   └── scheduling_history.png
    ├── database.py
    ├── requirements.txt
    ├── README.md
    └── .gitignore

## ⚙️ Installation and Setup

### 1. Clone Repository

    git clone https://github.com/Pranali-mcerc/Task-Scheduler-Optimization-System.git

### 2. Navigate to Project Directory

    cd Task-Scheduler-Optimization-System

### 3. Create Virtual Environment

    python -m venv venv

### 4. Activate Virtual Environment

For Windows PowerShell:

    .\venv\Scripts\Activate.ps1

### 5. Install Dependencies

    pip install -r requirements.txt

### 6. Run Application

    streamlit run app.py

## 🧠 How It Works

1. Loads task and resource information from CSV files.
2. Processes task durations and resource availability.
3. Generates a schedule using the Greedy algorithm.
4. Runs the CP-SAT optimization solver.
5. Compares both scheduling approaches.
6. Calculates scheduling and resource utilization metrics.
7. Visualizes results using interactive charts.
8. Stores scheduling history in SQLite.

## 🎯 Optimization Objectives

- **Lateness:** Focuses on reducing task lateness.
- **Makespan:** Focuses on minimizing overall schedule completion time.
- **Hybrid:** Combines scheduling objectives for balanced optimization.

## 📊 Application Screenshots

### 1. Home Dashboard

![Home Dashboard](assets/dashboard.png)

### 2. Optimization Results

![Optimization Results](assets/optimization_results.png)

### 3. Interactive Gantt Chart

![Gantt Chart](assets/gantt_chart.png)

### 4. Resource Utilization

![Resource Utilization](assets/resource_utilization.png)

### 5. Final Optimization Results

![Final Optimization Results](assets/final_optimization_results.png)

### 6. Scheduling History

![Scheduling History](assets/scheduling_history.png)

## 🧪 Testing

Run the test suite:

    pytest -v

Verify the CP-SAT solver:

    python -c "from src.greedy import load_tasks,load_resources; from src.cpsat_solver import solve_cpsat; t=load_tasks(); r=load_resources(); s,p=solve_cpsat(t,r); print('STATUS:',s); print('TASK COUNT:',len(p)); print('PLAN:',p)"

## 🔮 Future Enhancements

- Real-time task scheduling
- Advanced resource allocation
- Machine Learning-based task priority prediction
- Multi-user scheduling
- Cloud deployment
- Advanced performance analytics

## 👩‍💻 Author

**Pranali Golesar**

B.E. Artificial Intelligence and Data Science

GitHub: [Pranali-mcerc](https://github.com/Pranali-mcerc)

---

⭐ If you find this project interesting, consider giving it a star!
