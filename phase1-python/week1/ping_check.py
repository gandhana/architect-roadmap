import subprocess

servers = ["8.8.8.8", "1.1.1.1", "google.com", "10.255.255.1"]

for server in servers:
    result = subprocess.run(
        ["ping", "-4", "-n", "1", "-w", "1000", server],
        capture_output=True,
        text=True,
    )
    if "TTL=" in result.stdout:
        print(f"{server} is UP")
    else:
        print(f"{server} is DOWN")