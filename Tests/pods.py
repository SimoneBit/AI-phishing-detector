import time
import subprocess
import re
import csv
import sys

if len(sys.argv) < 2:
    print("Usage: python pods.py <seconds>")
    sys.exit(1)

input_value = sys.argv[1]

# Ensure the input value is a number
if not input_value.isdigit():
    print("Error: The input value must be a number.")
    sys.exit(1)

timemax = int(input_value)

# Get the initial time
start_time = time.time()

# Command to get the pods
command = "kubectl top pods"

i=0
data_stream = []

while (time.time() - start_time < timemax):
    i+=1
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    #get string of result
    data = result.stdout
    lines = data.strip().split('\n')
    n_pods = len(lines) - 1
    data_stream.append([i, n_pods])

    csv_file = "outputPods.csv"
    txt_file = "outputCPUPods.txt"

    if i%3 == 0:
        # Write to a CSV file
        
        with open(csv_file, mode='a', newline='') as file:
            # Write header only if file is empty
            writer = csv.writer(file)
            if file.tell() == 0:
                writer.writerow(["Time", "Number"])
            writer.writerows(data_stream)
        parsed_data = []
        print(f"Data written to {csv_file}")

        with open(txt_file, mode='a', newline='') as file:
            file.write(data)
    time.sleep(10)

