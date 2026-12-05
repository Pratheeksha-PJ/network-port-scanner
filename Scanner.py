
import socket
import ipaddress
import csv
import json
from datetime import datetime


# Common port and service mapping
services = {
    21: "FTP",
    22: "SSH",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
    33060: "MySQL X Protocol",
    8080: "HTTP Alternate"
}


def scan_ports(target, port_input):

    # Validate IP address
    try:
        ip = ipaddress.ip_address(target.strip())
        target = str(ip)

    except ValueError:
        raise ValueError("Invalid IP address!")

    # Validate port input
    if not port_input.strip():
        raise ValueError("Please enter at least one port number.")

    try:
        ports = [
            int(port.strip())
            for port in port_input.split(",")
        ]

        if any(port < 1 or port > 65535 for port in ports):
            raise ValueError("Port numbers must be between 1 and 65535.")

    except ValueError as error:
        if str(error) == "Port numbers must be between 1 and 65535.":
            raise
        raise ValueError("Please enter valid port numbers.")

    # Remove duplicate ports
    ports = sorted(set(ports))

    # Record scan date and time
    now = datetime.now()
    scan_time = now.strftime("%Y-%m-%d %H:%M:%S")
    timestamp = now.strftime("%Y%m%d_%H%M%S_%f")

    # Generate unique report filenames
    csv_filename = f"scan_results_{timestamp}.csv"
    json_filename = f"scan_results_{timestamp}.json"

    # Store scan results
    results = []

    # Select correct socket family
    socket_family = (
        socket.AF_INET6 if ip.version == 6
        else socket.AF_INET
    )

    # Scan each port
    for port in ports:

        my_socket = socket.socket(
            socket_family,
            socket.SOCK_STREAM
        )

        my_socket.settimeout(2)

        service = services.get(port, "Unknown Service")

        try:
            my_socket.connect((target, port))
            status = "OPEN"

        except ConnectionRefusedError:
            status = "CLOSED"

        except socket.timeout:
            status = "FILTERED / UNKNOWN"

        except OSError as error:
            status = f"ERROR: {error}"

        finally:
            my_socket.close()

        results.append({
            "Port": port,
            "Status": status,
            "Service": service
        })

    # Calculate scan summary
    open_ports = sum(
        1 for result in results
        if result["Status"] == "OPEN"
    )

    closed_ports = sum(
        1 for result in results
        if result["Status"] == "CLOSED"
    )

    filtered_ports = sum(
        1 for result in results
        if result["Status"] == "FILTERED / UNKNOWN"
    )

    error_ports = sum(
        1 for result in results
        if result["Status"].startswith("ERROR:")
    )

    # Prepare report
    report = {
        "target_ip": target,
        "scan_date_time": scan_time,

        "summary": {
            "total_ports": len(results),
            "open_ports": open_ports,
            "closed_ports": closed_ports,
            "filtered_ports": filtered_ports,
            "error_ports": error_ports
        },

        "results": results
    }

    # Generate CSV report
    with open(csv_filename, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "Target IP",
                "Scan Date & Time",
                "Port",
                "Status",
                "Service"
            ]
        )

        writer.writeheader()

        for result in results:
            writer.writerow({
                "Target IP": target,
                "Scan Date & Time": scan_time,
                **result
            })

    # Generate JSON report
    with open(json_filename, "w") as file:
        json.dump(report, file, indent=4)

    # Return results to Flask
    return {
        "report": report,
        "csv_filename": csv_filename,
        "json_filename": json_filename
    }


# Allow Scanner.py to run independently in the terminal
if __name__ == "__main__":

    target = input("Enter target IP address: ").strip()
    port_input = input("Enter ports separated by commas: ")

    try:
        scan_data = scan_ports(target, port_input)

        print("\nSCAN SUMMARY")
        print("=" * 55)

        for result in scan_data["report"]["results"]:
            print(
                f"Port {result['Port']:<5} | "
                f"{result['Status']:<20} | "
                f"{result['Service']}"
            )

        print("\nScan completed!")
        print("CSV report:", scan_data["csv_filename"])
        print("JSON report:", scan_data["json_filename"])

    except ValueError as error:
        print(error)
