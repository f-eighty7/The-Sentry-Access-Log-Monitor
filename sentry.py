import sys

if len(sys.argv) < 2:
    print("Error: Please provide a filename.")
    print("Usage: python sentry.py <file_path>")
    sys.exit(1)  # Abort the program


def analyze_logs(filename):
    count = 0

    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            line_split = line.split()

            if line_split[3] == "500":
                count += 1

    return count


errors = analyze_logs(sys.argv[1])

if errors > 10:
    print(f"[CRITICAL] Found {errors} errors.")
