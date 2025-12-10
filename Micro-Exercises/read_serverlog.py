with open("server.log", "r") as f:
    for line in f:
        line = line.strip()
        split_line = line.split()
        ip = split_line[0]

        if split_line[3] == "500":
            print(f"CRITICAL: [{ip}] caused a 500 error")
