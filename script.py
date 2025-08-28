# script.py
from datetime import datetime

print("Hello from Jenkins!")
with open("run_output.txt", "w") as f:
    f.write("Ran at: " + datetime.utcnow().isoformat() + "Z\n")
