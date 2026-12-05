# Network Port Scanner

A Python-based TCP Network Port Scanner with a Flask web dashboard that allows users to scan ports on a target IP address, check their status, and download scan reports in CSV and JSON formats.

## Features

- **IP address validation** — validates the target IP address before starting the scan.
- **Port scanning** — scans multiple user-specified TCP ports in a single scan.
- **Port status detection** — identifies ports as OPEN, CLOSED, or FILTERED / UNKNOWN based on connection results.
- **Service identification** — displays common service names associated with scanned ports.
- **Input validation** — checks port numbers, rejects invalid values, and removes duplicate ports.
- **Scan summary** — displays the total number of scanned ports along with open, closed, filtered, and error counts.
- **Report generation** — automatically saves scan results in CSV and JSON formats.
- **Report downloads** — allows users to download generated reports directly from the web dashboard.
- **Web interface** — provides a Flask-based dashboard with scan results and a responsive layout.

## Requirements

- Python 3.x
- Flask

The remaining modules used by the scanner, such as `socket`, `ipaddress`, `csv`, and `json`, are part of Python's standard library.

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/Pratheeksha-PJ/network_port_scanner.git
   ```

2. Navigate to the project directory:

   ```bash
   cd network_port_scanner
   ```

3. Install Flask:

   ```bash
   py -m pip install flask
   ```

4. Run the application:

   ```bash
   py app.py
   ```

5. Open the following address in your browser:

   ```text
   http://127.0.0.1:5000
   ```

6. Enter the target IP address and port numbers to start scanning.

## How It Works

1. The user enters a target IP address and a list of port numbers.
2. The application validates the IP address and port inputs.
3. Duplicate port numbers are removed before scanning.
4. The scanner attempts to establish TCP connections to the specified ports.
5. Each port is assigned a status based on the connection result.
6. The results are displayed on the Flask dashboard.
7. CSV and JSON reports are generated and made available for download.

## Port Status Explanation

| Status | Description |
|---|---|
| OPEN | A TCP connection was successfully established. |
| CLOSED | The target actively refused the connection. |
| FILTERED / UNKNOWN | The connection timed out, so the port status could not be confirmed. |
| ERROR | An unexpected error occurred while scanning the port. |

## Scan Reports

The scanner generates two types of reports:

- **CSV Report** — stores port numbers, service names, and scan statuses in a tabular format.
- **JSON Report** — stores the scan summary and individual port results in a structured format.

Both reports are automatically saved and can be downloaded directly from the web dashboard.

## Project Structure

```text
network_port_scanner/
│
├── Scanner.py          # Core port scanning logic
├── app.py              # Flask web application
├── .gitignore
│
├── templates/
│   └── index.html      # Dashboard interface
│
└── static/
    └── style.css       # Dashboard styling
```

## Known Limitations

- The scanner checks TCP ports only; it does not perform UDP scanning.
- FILTERED / UNKNOWN indicates a connection timeout and does not confirm that a firewall is blocking the port.
- Scan duration depends on the number of ports scanned and the response time of the target.
- The scanner checks only the ports specified by the user.

## Responsible Usage

This tool is intended for educational purposes and authorized network testing.

Only scan devices and IP addresses that you own or have explicit permission to test.

## Author

Created as a Python and networking practice project to explore TCP connections, socket programming, port scanning, input validation, and Flask web development.

