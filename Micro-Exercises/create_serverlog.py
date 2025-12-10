# SETUP SCRIPT - RUN ONCE
log_data = """10.0.0.1 - GET /index.html 200
10.0.0.2 - GET /contact 500
10.0.0.3 - GET /about 200
10.0.0.4 - GET /api/v1 500
"""

with open("server.log", "w") as f:
    f.write(log_data)

print("File 'server.log' created successfully!")
