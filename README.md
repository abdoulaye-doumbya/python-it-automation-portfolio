# Multi-Server Network Diagnostic Tool

## Project Overview

The Multi-Server Network Diagnostic Tool is a Python-based project designed to test network connectivity to multiple servers.

The tool checks whether selected servers are reachable through a TCP connection on port 443 (HTTPS). It also measures connection response time and generates a diagnostic summary.

This project demonstrates practical Python programming and basic network troubleshooting skills.

## Project Objectives

- Test connectivity to multiple servers.
- Verify TCP connections on port 443.
- Measure server connection response times.
- Identify successful and failed connections.
- Generate a simple network diagnostic report.

## Technologies Used

- Python 3
- Python Socket Library
- Time Module
- DateTime Module
- TCP/IP Networking
- HTTPS (Port 443)
- Windows PowerShell
- GitHub

## Servers Tested

The tool currently tests three public servers:

| Server | Hostname | Port |
|---|---|---|
| Google | google.com | 443 |
| GitHub | github.com | 443 |
| Example | example.com | 443 |

## How It Works

1. The program loads a list of target servers.
2. It attempts to establish a TCP connection to each server.
3. It measures the connection response time.
4. It displays SUCCESS or FAILED for each test.
5. It generates a summary of the diagnostic results.

## Installation and Execution

### Requirements

- Python 3 installed on your computer.
- An active internet connection.

### Run the Program

Clone this repository:

```bash
git clone https://github.com/abdoulaye-doumbya/python-it-automation-portfolio.git
```

Navigate to the project folder:

```bash
cd python-it-automation-portfolio
```

Run the script:

```bash
python network_diagnostic.py
```

## Test Results

The program was successfully tested on a Windows computer using Python and PowerShell.

| Server | Result |
|---|---|
| Google | SUCCESS |
| GitHub | SUCCESS |
| Example | SUCCESS |

**Test Summary:**
- Servers tested: 3
- Successful connections: 3
- Failed connections: 0

*Response times may vary depending on network conditions.*

## Diagnostic Test Screenshot

![Network Diagnostic Results](network-diagnostic-results.png)

## Skills Demonstrated

- Python scripting
- Network connectivity troubleshooting
- TCP/IP fundamentals
- Port testing
- Basic network diagnostics
- Error handling
- Technical documentation

## Future Improvements

- Allow users to enter custom server addresses.
- Support testing multiple network ports.
- Export diagnostic results to a CSV report.
- Add DNS resolution checks.
- Improve diagnostic reporting.

## Author

**Abdoulaye Doumbya**

Bachelor of Science in Cloud and Network Engineering  
Western Governors University (WGU)

GitHub: [abdoulaye-doumbya](https://github.com/abdoulaye-doumbya)

Portfolio: [My Professional Portfolio](https://abdoulaye-doumbya.github.io/)

---

*This is an independent personal learning project. It does not contain WGU assessment solutions, restricted lab materials, or confidential information.*
