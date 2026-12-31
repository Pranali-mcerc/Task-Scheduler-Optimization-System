\# 📅 Task Scheduler Optimization System



An intelligent task scheduling and optimization platform that uses \*\*Greedy Heuristic\*\* and \*\*Google OR-Tools CP-SAT\*\* to allocate tasks to suitable resources while considering task dependencies, deadlines, skills, and working-hour constraints.



\## 🚀 Project Overview



The Task Scheduler Optimization System is designed to simplify complex scheduling problems by automatically assigning tasks to qualified resources and generating optimized schedules.



It provides an interactive dashboard to compare scheduling algorithms, analyze performance metrics, visualize task allocation through Gantt charts, and maintain scheduling history.



\## ✨ Key Features



\- \*\*Intelligent Task Scheduling:\*\* Automatically schedules tasks based on their requirements.

\- \*\*Greedy Heuristic:\*\* Generates a schedule using a heuristic-based approach.

\- \*\*CP-SAT Optimization:\*\* Uses Google OR-Tools constraint programming for optimization.

\- \*\*Resource Allocation:\*\* Assigns tasks to resources based on required skills.

\- \*\*Dependency Management:\*\* Considers task dependencies during scheduling.

\- \*\*Deadline Management:\*\* Evaluates task completion against deadlines.

\- \*\*Interactive Gantt Chart:\*\* Visualizes task timelines and resource assignments.

\- \*\*Performance Comparison:\*\* Compares Greedy and CP-SAT scheduling results.

\- \*\*Resource Utilization:\*\* Displays allocated working hours for each resource.

\- \*\*Scheduling History:\*\* Stores and displays previous scheduling runs using SQLite.

\- \*\*CSV Export:\*\* Allows users to download the optimized schedule.



\## 🛠️ Technology Stack



| Technology | Purpose |

|---|---|

| Python | Core programming language |

| Streamlit | Interactive dashboard |

| Google OR-Tools | CP-SAT optimization |

| Pandas | Data processing |

| NumPy | Numerical operations |

| Plotly | Interactive visualizations |

| SQLite | Scheduling history storage |

| Pytest | Testing |



\## 🏗️ Project Architecture



```text

Task-Scheduler-Optimization-System/

│

├── app.py

│

├── data/

│   ├── tasks.csv

│   └── resources.csv

│

├── src/

│   ├── \_\_init\_\_.py

│   ├── greedy.py

│   ├── cpsat\_solver.py

│   ├── metrics.py

│   └── database.py

│

├── tests/

│   └── test\_sched.py

│

├── assets/

│

├── requirements.txt

├── README.md

├── .gitignore

└── database.py

```



\## ⚙️ Installation and Setup



\### 1. Clone the Repository



```bash

git clone https://github.com/Pranali-mcerc/Task-Scheduler-Optimization-System.git

```



\### 2. Navigate to the Project Directory



```bash

cd Task-Scheduler-Optimization-System

```



\### 3. Create a Virtual Environment



```bash

python -m venv venv

```



\### 4. Activate the Virtual Environment



\*\*Windows PowerShell:\*\*



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 5. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 6. Run the Application



```bash

streamlit run app.py

```



Open the local URL displayed in your terminal to access the dashboard.



\## 📊 How It Works



1\. Load task and resource information from CSV files.

2\. Configure the scheduling horizon and optimization objective.

3\. Run the Greedy Heuristic scheduling algorithm.

4\. Run the CP-SAT optimization algorithm.

5\. Compare the generated schedules using performance metrics.

6\. Visualize optimized task allocation using the interactive Gantt chart.

7\. Analyze resource utilization.

8\. Download the final optimized schedule as a CSV file.

9\. Review previous scheduling runs.



\## 🎯 Optimization Objectives



The system supports three optimization objectives:



\- \*\*Lateness:\*\* Focuses on reducing task lateness.

\- \*\*Makespan:\*\* Focuses on reducing the overall schedule completion time.

\- \*\*Hybrid:\*\* Combines scheduling objectives.



\## 📈 Dashboard Modules



\- Project Overview

\- Task Details

\- Resource Details

\- Scheduler Settings

\- Greedy vs CP-SAT Comparison

\- Optimization KPIs

\- Interactive Gantt Chart

\- Resource Utilization

\- Final Optimized Schedule

\- Scheduling History



\## 🧪 Testing



Run the test suite using:



```bash

pytest -v

```



\## 🔮 Future Enhancements



\- Dynamic task priority management.

\- Advanced resource allocation strategies.

\- Real-time scheduling updates.

\- Additional optimization algorithms.

\- Advanced scheduling analytics.

\- Enhanced reporting and visualization.



\## 👩‍💻 Author



\*\*Pranali Golesar\*\*



GitHub: \[Pranali-mcerc](https://github.com/Pranali-mcerc)



\## 📄 License



This project is developed for educational and portfolio purposes.

