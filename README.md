\# Task Scheduler Optimization System



An intelligent task scheduling and resource optimization platform built using Python, Streamlit, and Google OR-Tools CP-SAT Solver. The system compares Greedy Heuristic scheduling with constraint-based optimization to generate efficient task schedules and visualize resource utilization.



\## 🚀 Project Overview



The Task Scheduler Optimization System is designed to automate task allocation and scheduling while considering resource availability, task duration, and scheduling objectives.



It provides two scheduling approaches:



\- \*\*Greedy Algorithm:\*\* Generates a schedule using a heuristic-based approach.

\- \*\*CP-SAT Solver:\*\* Uses constraint programming to find an optimized schedule.



The application compares both approaches and displays scheduling results through an interactive dashboard.



\## ✨ Key Features



\- Automated task scheduling

\- Greedy algorithm-based scheduling

\- Google OR-Tools CP-SAT optimization

\- Comparison of Greedy and CP-SAT results

\- Multiple optimization objectives

\- Interactive Gantt chart visualization

\- Resource utilization analysis

\- Final optimized schedule

\- Scheduling history stored in SQLite

\- CSV data import

\- Downloadable scheduling results

\- Interactive Streamlit dashboard



\## 🛠️ Technology Stack



| Technology | Purpose |

|---|---|

| Python | Core programming language |

| Streamlit | Interactive web application |

| Google OR-Tools | Constraint-based optimization |

| Pandas | Data processing and analysis |

| Plotly | Interactive visualizations |

| SQLite | Scheduling history database |

| Pytest | Unit testing |



\## 📂 Project Structure



&#x20;   Task-Scheduler-Optimization-System

&#x20;   │

&#x20;   ├── app.py

&#x20;   │

&#x20;   ├── data

&#x20;   │   ├── tasks.csv

&#x20;   │   └── resources.csv

&#x20;   │

&#x20;   ├── src

&#x20;   │   ├── \_\_init\_\_.py

&#x20;   │   ├── greedy.py

&#x20;   │   ├── cpsat\_solver.py

&#x20;   │   ├── metrics.py

&#x20;   │   └── database.py

&#x20;   │

&#x20;   ├── tests

&#x20;   │   └── test\_sched.py

&#x20;   │

&#x20;   ├── assets

&#x20;   │   ├── dashboard.png

&#x20;   │   ├── optimization\_results.png

&#x20;   │   ├── gantt\_chart.png

&#x20;   │   ├── resource\_utilization.png

&#x20;   │   ├── final\_optimization\_results.png

&#x20;   │   └── scheduling\_history.png

&#x20;   │

&#x20;   ├── database.py

&#x20;   ├── requirements.txt

&#x20;   ├── README.md

&#x20;   └── .gitignore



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



For Windows PowerShell:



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



The application will open in your default browser.



\## 🧠 How the System Works



1\. Loads task and resource information from CSV files.

2\. Processes task durations and resource availability.

3\. Generates a schedule using the Greedy algorithm.

4\. Runs the CP-SAT optimization solver.

5\. Compares the results from both scheduling approaches.

6\. Calculates scheduling and resource utilization metrics.

7\. Visualizes the optimized schedule using interactive charts.

8\. Stores scheduling results in the SQLite database.



\## 🎯 Optimization Objectives



The system supports different scheduling objectives:



\- \*\*Lateness:\*\* Focuses on reducing task lateness.

\- \*\*Makespan:\*\* Focuses on minimizing the overall schedule completion time.

\- \*\*Hybrid:\*\* Combines scheduling objectives for balanced optimization.



\## 📊 Dashboard Modules



\### 1. Home Dashboard



Provides an overview of tasks, resources, and scheduling information.



!\[Home Dashboard](assets/dashboard.png)



\### 2. Optimization Results



Displays the comparison between Greedy and CP-SAT scheduling approaches.



!\[Optimization Results](assets/optimization\_results.png)



\### 3. Interactive Gantt Chart



Visualizes task allocation, start times, end times, and resource assignments.



!\[Gantt Chart](assets/gantt\_chart.png)



\### 4. Resource Utilization



Displays resource allocation and utilization through interactive charts.



!\[Resource Utilization](assets/resource\_utilization.png)



\### 5. Final Optimization Results



Displays the final optimized task schedule and related scheduling information.



!\[Final Optimization Results](assets/final\_optimization\_results.png)



\### 6. Scheduling History



Maintains previously generated scheduling results using SQLite.



!\[Scheduling History](assets/scheduling\_history.png)



\## 🧪 Testing



Run the test suite using:



```bash

pytest -v

```



To verify the CP-SAT solver independently:



```bash

python -c "from src.greedy import load\_tasks,load\_resources; from src.cpsat\_solver import solve\_cpsat; t=load\_tasks(); r=load\_resources(); s,p=solve\_cpsat(t,r); print('STATUS:',s); print('TASK COUNT:',len(p)); print('PLAN:',p)"

```



\## 🔮 Future Enhancements



\- Real-time task scheduling

\- Advanced resource allocation strategies

\- Machine Learning-based task priority prediction

\- Multi-user scheduling support

\- Cloud-based deployment

\- Advanced performance analytics

\- Automated schedule recommendations



\## 👩‍💻 Author



\*\*Pranali Golesar\*\*



B.E. Artificial Intelligence and Data Science



GitHub: \[Pranali-mcerc](https://github.com/Pranali-mcerc)



\---



⭐ If you find this project interesting, consider giving it a star!

