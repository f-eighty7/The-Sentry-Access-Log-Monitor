# The raw log line
raw_log = "192.168.1.1 - [10/Dec/2025] GET /index.html 200"

# STEP 1: Split the raw_log into a list of words using default spacing
log_parts = raw_log.split()

# Debug: Print this to see which index holds which word!
print(log_parts)

# STEP 2: Grab the specific pieces we need by their Index [0], [1], etc.
# Look at the print output to find the right numbers.
ip_address = log_parts[0]  # <--- Fill in the index number for the IP
file_path = log_parts[4]  # <--- Fill in the index number for /index.html
status_code = log_parts[5]  # <--- Fill in the index number for 200

# STEP 3: Create the dictionary
parsed_data = {
    "ip": ip_address,
    "path": file_path,
    # Remember the constraint: Convert status_code to an integer!
    "status": int(status_code),
}

# Print the result
print(parsed_data)
