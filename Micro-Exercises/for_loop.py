log_list = [
    "192.168.1.10 - [10/Dec/2025] GET /home 200",
    "192.168.1.11 - [10/Dec/2025] GET /dashboard 500",
    "192.168.1.12 - [10/Dec/2025] GET /login 200",
]

# Write your loop here
for line in log_list:
    # 1. Split the 'line' variable
    parts = line.split()

    # 2. Extract the IP (index 0) and Status (index 5)
    ip = parts[0]
    status = int(parts[5])

    # 3. Check if status is 500
    if status == 500:
        # 4. Print the alert using the IP variable
        print(f"ALERT: {ip} failed")
