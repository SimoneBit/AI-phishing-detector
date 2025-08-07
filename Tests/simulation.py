import subprocess
import re
import csv
import random

def run_command(command):
    """Run a terminal command and return its output as a string."""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Command failed with return code {result.returncode}: {result.stderr.strip()}")
        command_output = result.stdout.strip()
        
        # Extract specific values
        latency_average = re.search(r"latency average:\s+([\d.]+ms)", command_output)
        latency_max = re.search(r"latency max:\s+([\d.]+ms)", command_output)
        rps = re.search(r"rps:\s+([\d.]+) requests per sec", command_output)

        values = [
            latency_average.group(1) if latency_average else None,
            latency_max.group(1) if latency_max else None,
            rps.group(1) if rps else None
        ]

        return values
    
    except Exception as e:
        print(f"Error running command: {e}")
        return ""

output_file = "command_results.csv"


results = []

for i in range(60):
    thread = random.randint(1, 3)
    connection = random.randint(10, 100)
    command = f"winrk http://192.168.1.116:30070/ -t {thread} -c {connection} -d 15"
    result = run_command(command)
    results.append(result)

with open(output_file, mode='a', newline='') as file:
    # Write header only if file is empty
    writer = csv.writer(file)
    if file.tell() == 0:
        writer.writerow(["latency average", "latency max", "rps"])
    for result in results:
        writer.writerow(result)
results = []

for i in range(1,60):
    thread = random.randint(2*i, 5*i)
    connection = random.randint(10, 100)
    command = f"winrk http://192.168.1.116:30070/ -t {thread} -c {connection} -d 15"
    result = run_command(command)
    results.append(result)

with open(output_file, mode='a', newline='') as file:
    # Write header only if file is empty
    writer = csv.writer(file)
    for result in results:
        writer.writerow(result)
results = []

for i in range(80):
    thread = random.randint(40, 50)
    connection = 100
    command = f"winrk http://192.168.1.116:30070/ -t {thread} -c {connection} -d 15"
    result = run_command(command)
    results.append(result)

with open(output_file, mode='a', newline='') as file:
    # Write header only if file is empty
    writer = csv.writer(file)
    for result in results:
        writer.writerow(result)
results = []

for i in range(1,60):
    thread = random.randint(40 // i, 50 // i)
    connection = random.randint(10, 100)
    command = f"winrk http://192.168.1.116:30070/ -t {thread} -c {connection} -d 15"
    result = run_command(command)
    results.append(result)

with open(output_file, mode='a', newline='') as file:
    # Write header only if file is empty
    writer = csv.writer(file)
    for result in results:
        writer.writerow(result)
results = []






