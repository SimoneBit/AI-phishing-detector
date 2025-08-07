import sys
import time
import subprocess
import re
import csv

if len(sys.argv) < 2:
    print("Usage: python nodes.py <seconds>")
    sys.exit(1)

input_value = sys.argv[1]

# Ensure the input value is a number
if not input_value.isdigit():
    print("Error: The input value must be a number.")
    sys.exit(1)

timemax = int(input_value)


# Get the initial time
start_time = time.time()

# Command to get the nodes
command = "kubectl top nodes"

i=0
parsed_data = []

while (time.time() - start_time < timemax):
    i+=1
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    data = result.stdout
    lines = data.strip().split('\n')
    headers = lines[0].split()
    rows = lines[2:]

    
    for row in rows:
        columns = re.split(r'\s{2,}', row)
        name = columns[0]
        cpu_percent = columns[2].removesuffix("%")
        parsed_data.append([name, cpu_percent])

    if i%3 == 0:
        # Write to a CSV file
        csv_file = "outputNodes.csv"
        with open(csv_file, mode='a', newline='') as file:
            # Write header only if file is empty
            writer = csv.writer(file)
            if file.tell() == 0:
                writer.writerow(["NAME", "CPU%"])
            writer.writerows(parsed_data)
        parsed_data = []
        print(f"Data written to {csv_file}")
    time.sleep(10)



