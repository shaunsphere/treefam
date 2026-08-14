
import sys
import platform
from datetime import datetime

file_path = sys.argv[1]

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

print(content)
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

# Create logfile name
logfile = f"os_info_{timestamp}.log"

# Get OS information
os_name = platform.system()
os_version = platform.version()
os_release = platform.release()
machine = platform.machine()
processor = platform.processor()
hostname = platform.node()
python_version = platform.python_version()

# Write information to logfile
with open(logfile, "w", encoding="utf-8") as file:
    file.write(f"Timestamp:       {datetime.now()}\n")
    file.write(f"Hostname:        {hostname}\n")
    file.write(f"OS:              {os_name}\n")
    file.write(f"OS Release:      {os_release}\n")
    file.write(f"OS Version:      {os_version}\n")
    file.write(f"Machine:         {machine}\n")
    file.write(f"Processor:       {processor}\n")
    file.write(f"Python Version:  {python_version}\n")
    file.write(f"File Content:    {content}\n")

print(f"OS information written to: {logfile}")
