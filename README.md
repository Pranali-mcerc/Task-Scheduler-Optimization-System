# 📅 Task Scheduler Optimization System

An intelligent task scheduling and optimization platform powered by **Python, Greedy Heuristic, and Google OR-Tools CP-SAT**.

The system automatically allocates tasks to qualified resources while considering dependencies, deadlines, skills, and working-hour constraints.

## 🚀 Project Overview

Task Scheduler Optimization System simplifies complex scheduling problems through intelligent algorithms.

It provides an interactive dashboard to generate optimized schedules, compare algorithms, analyze resource utilization, and visualize task allocation using interactive Gantt charts.

## ✨ Key Features

- Intelligent task scheduling
- Greedy Heuristic scheduling algorithm
- Google OR-Tools CP-SAT optimization
- Skill-based resource allocation
- Task dependency management
- Deadline-aware scheduling
- Interactive Gantt chart visualization
- Greedy vs CP-SAT performance comparison
- Resource utilization analysis
- Scheduling history using SQLite
- Optimized schedule CSV download

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Interactive dashboard |
| Google OR-Tools | Constraint optimization |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Plotly | Interactive charts |
| SQLite | Database |
| Pytest | Testing |

## 📁 Project Structure

    Task-Scheduler-Optimization-System
    │
    ├── app.py
    │
    ├── data
    │   ├── tasks.csv
    │   └── resources.csv
    │
    ├── src
    │   ├── __init__.py
    │   ├── greedy.py
    │   ├── cpsat_solver.py
    │   ├── metrics.py
    │   └── database.py
    │
    ├── tests
    │   └── test_sched.py
    │
    ├── assets
    │
    ├── requirements.txt
    ├── README.md
    └── .gitignore

## ⚙️ Installation and Setup

### 1. Clone Repository

    git clone https://github.com/Pranali-mcerc/Task-Scheduler-Optimization-System.git

### 2. Navigate to Project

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

Open the localhost URL displayed in the terminal.

## 📊 How the System Works

1. Loads task and resource information from CSV files.
2. Configures scheduling parameters.
3. Executes the Greedy scheduling algorithm.
4. Executes the CP-SAT optimization algorithm.
5. Compares scheduling performance.
6. Displays optimized task allocation through a Gantt chart.
7. Analyzes resource utilization.
8. Generates the final optimized schedule.
9. Allows CSV export and scheduling history review.

## 🎯 Optimization Objectives

The application supports three optimization objectives:

- **Lateness:** Focuses on reducing task lateness.
- **Makespan:** Focuses on reducing overall schedule completion time.
- **Hybrid:** Combines scheduling objectives.

## 📈 Dashboard Modules

- Project Overview
- Task Details
- Resource Details
- Scheduler Settings
- Optimization Results
- Performance Comparison
- KPI Analysis
- Interactive Gantt Chart
- Resource Utilization
- Final Optimized Schedule
- Scheduling History

## 🧪 Testing

Run the tests using:

    pytest -v

## 🔮 Future Enhancements

- Dynamic task priority management
- Advanced resource allocation
- Real-time scheduling updates
- Additional optimization algorithms
- Advanced scheduling analytics
- Enhanced reporting

## 👩‍💻 Author

**Pranali Golesar**

GitHub: [Pranali-mcerc](https://github.com/Pranali-mcerc)

## 📄 License

Developed for educational and portfolio purposes.
