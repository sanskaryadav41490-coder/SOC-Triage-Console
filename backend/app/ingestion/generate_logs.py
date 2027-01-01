
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

TOTAL_EVENTS = 20000
BASE_TIME = datetime(2026, 12, 28, 8, 0, 0)

events = []

linux_users = ["root", "admin", "ubuntu", "john", "alice"]
windows_users = ["Administrator", "SYSTEM", "John", "Alice", "Guest"]
ips = [
    "192.168.1.10",
    "192.168.1.20",
    "10.0.0.15",
    "203.0.113.50",
    "198.51.100.25"
]

def add_event(source, event_type, host, message,
              username=None, source_ip=None, process=None,
              timestamp=None, severity="low"):

    events.append({
        "timestamp": (timestamp or BASE_TIME).isoformat(),
        "source": source,
        "event_type": event_type,
        "host": host,
        "username": username,
        "source_ip": source_ip,
        "process": process,
        "message": message,
        "severity": severity
    })


# Generate normal Linux and Windows events
for i in range(TOTAL_EVENTS - 12):
    timestamp = BASE_TIME + timedelta(seconds=random.randint(0, 86400))

    if random.choice(["linux", "windows"]) == "linux":
        username = random.choice(linux_users)
        ip = random.choice(ips)

        add_event(
            "linux",
            random.choice(["login_success", "login_failed", "syslog"]),
            f"linux-server-{random.randint(1, 5)}",
            f"Linux authentication activity for {username}",
            username=username,
            source_ip=ip,
            timestamp=timestamp
        )
    else:
        username = random.choice(windows_users)

        add_event(
            "windows",
            random.choice(["process_started", "login_success", "system_event"]),
            f"windows-pc-{random.randint(1, 5)}",
            f"Windows system activity by {username}",
            username=username,
            process=random.choice(["explorer.exe", "notepad.exe", "chrome.exe"]),
            timestamp=timestamp
        )


# Incident 1: Brute force followed by successful login
attack_time = BASE_TIME + timedelta(hours=2)

for i in range(10):
    add_event(
        "linux",
        "login_failed",
        "linux-server-1",
        "Failed SSH login attempt",
        username="admin",
        source_ip="203.0.113.99",
        timestamp=attack_time + timedelta(seconds=i * 10),
        severity="medium"
    )

add_event(
    "linux",
    "login_success",
    "linux-server-1",
    "Successful SSH login after repeated failures",
    username="admin",
    source_ip="203.0.113.99",
    timestamp=attack_time + timedelta(minutes=3),
    severity="high"
)


# Incident 2: New administrator account
add_event(
    "windows",
    "user_created",
    "windows-pc-1",
    "New administrator account created: backup_admin",
    username="backup_admin",
    timestamp=BASE_TIME + timedelta(hours=4),
    severity="high"
)


# Incident 3: Suspicious PowerShell execution
add_event(
    "windows",
    "powershell_execution",
    "windows-pc-2",
    "Suspicious encoded PowerShell command detected",
    username="John",
    process="powershell.exe",
    timestamp=BASE_TIME + timedelta(hours=5),
    severity="high"
)


# Sort events by timestamp
events.sort(key=lambda x: x["timestamp"])

# Save JSON Lines file
output_path = Path("data/sample_logs/synthetic_events.jsonl")
output_path.parent.mkdir(parents=True, exist_ok=True)

with output_path.open("w", encoding="utf-8") as file:
    for event in events:
        file.write(json.dumps(event) + "\n")

print("Synthetic log generation completed!")
print(f"Total events: {len(events)}")
print(f"Output file: {output_path}")
print("Planted incidents: 3")
