
# System Health Monitor

A Python-based system monitoring tool that tracks CPU, Memory, and Disk utilization in real time and generates health reports automatically.

## Overview

System Health Monitor is a lightweight monitoring application designed to help users analyze system resource usage. The tool collects system metrics, determines overall health status, and stores monitoring data in log and report files for future reference.

This project demonstrates core DevOps concepts such as monitoring, logging, automation, and system administration.

---

## Features

- Real-time CPU usage monitoring
- Memory utilization tracking
- Disk usage monitoring
- Automatic system health assessment
- Report generation
- Log file creation and maintenance
- Simple command-line interface
- Lightweight and easy to use

---

## Technologies Used

- Python 3
- psutil
- Git
- GitHub

---

## Project Structure

```text
system-health-monitor
│
├── monitor.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── logs
│
├── reports
│
└── screenshots
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/system-health-monitor.git
```

### 2. Navigate to the Project Directory

```bash
cd system-health-monitor
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Execute the following command:

```bash
python monitor.py
```

---

## Sample Output

```text
=====================================
        SYSTEM HEALTH REPORT
=====================================

Timestamp     : 2026-06-12 11:45:12

CPU Usage     : 15.0 %
Memory Usage  : 52.1 %
Disk Usage    : 40.7 %

System Status : HEALTHY

=====================================

Report generated successfully!
```

---

## Generated Files

### Report File

Location:

```text
reports/report.txt
```

Contains the latest system health report.

### Log File

Location:

```text
logs/health.log
```

Stores historical monitoring records each time the application runs.

---

## Screenshot

Place your screenshot in:

```text
screenshots/output.png
```

Then uncomment the following line after uploading the image:

```markdown
![System Health Monitor Output](screenshots/output.png)
```

---

## DevOps Concepts Demonstrated

- System Monitoring
- Resource Utilization Analysis
- Logging
- Automation
- Reporting
- Linux/Windows System Administration Basics
- Version Control with Git

---

## Future Enhancements

- Email alert notifications
- Threshold-based warnings
- CSV report generation
- Docker containerization
- Grafana dashboard integration
- Prometheus metrics support
- AWS deployment
- Scheduled monitoring using cron jobs or Task Scheduler

---

## Learning Outcomes

Through this project, I gained practical experience in:

- Python scripting
- System monitoring techniques
- Log management
- Report generation
- Working with third-party Python libraries
- Git and GitHub workflow
- Basic DevOps practices

---

## Author

Shaik Saniya Afrien
