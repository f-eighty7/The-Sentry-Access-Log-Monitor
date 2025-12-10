import random

# setup_project.py
ips = ["192.168.1.1", "10.0.0.5", "172.16.0.22"]
paths = ["/index", "/login", "/dashboard", "/api/data"]
statuses = [200, 200, 200, 200, 500]  # Mostly 200s, some 500s

with open("production.log", "w") as f:
    for _ in range(100):
        ip = random.choice(ips)
        path = random.choice(paths)
        status = random.choice(statuses)
        # Format: IP - PATH STATUS
        f.write(f"{ip} - {path} {status}\n")

print("production.log generated with 100 entries.")
