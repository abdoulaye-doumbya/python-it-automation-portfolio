
import socket
import time
from datetime import datetime

SERVERS = [
    ("Google", "google.com", 443),
    ("GitHub", "github.com", 443),
    ("Example", "example.com", 443),
]


def check_server(name, host, port):
    print(f"\nTesting: {name} ({host}:{port})")

    start_time = time.perf_counter()

    try:
        with socket.create_connection((host, port), timeout=5):
            elapsed = (time.perf_counter() - start_time) * 1000

            print("Status: SUCCESS")
            print(f"Response time: {elapsed:.2f} ms")
            return True

    except (socket.timeout, OSError) as error:
        print("Status: FAILED")
        print(f"Error: {error}")
        return False


def main():
    print("=" * 50)
    print("MULTI-SERVER NETWORK DIAGNOSTIC TOOL")
    print("=" * 50)
    print(f"Date: {datetime.now()}")

    successful = 0

    for name, host, port in SERVERS:
        if check_server(name, host, port):
            successful += 1

    print("\n" + "=" * 50)
    print("DIAGNOSTIC SUMMARY")
    print("=" * 50)
    print(f"Servers tested: {len(SERVERS)}")
    print(f"Successful: {successful}")
    print(f"Failed: {len(SERVERS) - successful}")
    print("=" * 50)


if __name__ == "__main__":
    main()
