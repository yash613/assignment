import subprocess
import json
import socket
from datetime import datetime

services = ["httpd", "rabbitmq-server", "postgresql"]

host_name = socket.gethostname()


def check_service(service):
    try:
        result = subprocess.run(
            ["systemctl", "is-active", service],
            capture_output=True,
            text=True
        )
        status = result.stdout.strip()
        return "UP" if status == "active" else "DOWN"
    except Exception:
        return "DOWN"


for service in services:
    service_status = check_service(service)

    payload = {
        "service_name": service,
        "service_status": service_status,
        "host_name": host_name
    }

    timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%S")
    file_name = f"{service}-status-{timestamp}.json"

    with open(file_name, "w") as f:
        json.dump(payload, f, indent=2)

    print(f"{file_name} created")