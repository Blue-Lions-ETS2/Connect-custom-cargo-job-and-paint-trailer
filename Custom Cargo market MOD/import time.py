import time
import random

messages = [
    "Performing system check...",
    "Executing disk cleanup...",
    "Optimizing memory...",
    "Checking network connection...",
    "Performing security scan...",
    "Analyzing log files...",
    "Creating backup...",
    "Installing updates...",
    "Clearing cache...",
    "Preparing for system reboot...",
    "Scanning for malware...",
    "Updating system drivers...",
    "Synchronizing system clock...",
    "Testing hardware components...",
    "Verifying software integrity..."
]

while True:
    message = random.choice(messages)
    print(message)
    time.sleep(random.uniform(1, 3))  # Wait randomly between 1 and 3 seconds