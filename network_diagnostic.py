
import socket
from datetime import datetime

def check_connection(host, port):
    print("=" * 45)
    print("NETWORK DIAGNOSTIC TOOL")
    print("=" * 45)

    print(f"Target: {host}")
    print(f"Port: {port}")
    print(f"Time: {datetime.now()}")

    try:
        with socket.create_connection((host, port), timeout=5):
            print("Status: SUCCESS")
            print("The server is reachable.")

    except (socket.timeout, OSError) as error:
        print("Status: FAILED")
        print(f"Connection error: {error}")

    print("=" * 45)


if __name__ == "__main__":
    check_connection("example.com", 443)
