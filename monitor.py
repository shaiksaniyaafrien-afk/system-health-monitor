
import psutil
from datetime import datetime

# Current Time
current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# CPU Usage
cpu_usage = psutil.cpu_percent(interval=1)

# Memory Usage
memory = psutil.virtual_memory()
memory_usage = memory.percent

# Disk Usage (Windows)
disk = psutil.disk_usage('C:\\')
disk_usage = disk.percent

# Determine Health Status
status = "HEALTHY"

if cpu_usage > 80 or memory_usage > 80 or disk_usage > 80:
    status = "WARNING"

# Create Report
report = f"""
=====================================
        SYSTEM HEALTH REPORT
=====================================

Timestamp     : {current_time}

CPU Usage     : {cpu_usage} %
Memory Usage  : {memory_usage} %
Disk Usage    : {disk_usage} %

System Status : {status}

=====================================
"""

# Display Report
print(report)

# Save Report File
with open("reports/report.txt", "w") as report_file:
    report_file.write(report)

# Save Log File
with open("logs/health.log", "a") as log_file:
    log_file.write(report + "\n")

print("Report generated successfully!")