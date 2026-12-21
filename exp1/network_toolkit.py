"""Computer Networks Lab - Experiment 1: network checks in Python.

This program does the same checks as the Windows commands in Experiment 1
(ipconfig, ping, nslookup, tracert) with the Python standard library only.
It needs no extra packages and runs on Windows, Linux and macOS.

Run:  python network_toolkit.py
"""

import shutil
import socket
import subprocess
import sys
import time
import uuid

# Targets for the reachability test (TCP connect test, port 53).
PING_TARGETS = [
    ("127.0.0.1", 53),   # Local loopback address
    ("8.8.8.8", 53),     # Public address (Google public DNS)
]

# Domain names for the name resolution test.
DNS_NAMES = ["google.com", "wikipedia.org"]
DNS_BAD_NAME = "notadomain.invalidxyz"

PING_COUNT = 3
PING_TIMEOUT = 3.0


def show_title(title):
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


def local_ip_address():
    """Find the local IP address used to reach the outside network."""
    probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # A UDP connect sends no data. It only selects the local interface.
        probe.connect(("8.8.8.8", 53))
        return probe.getsockname()[0]
    except OSError:
        pass
    finally:
        probe.close()

    # Fallback: resolve the host name.
    try:
        return socket.gethostbyname(socket.gethostname())
    except OSError:
        return "Not found"


def mac_address():
    """Return the MAC address of the main network interface."""
    node = uuid.getnode()
    raw = "%012X" % node
    pretty = "-".join(raw[i:i + 2] for i in range(0, 12, 2))
    return pretty


def section_local_config():
    show_title("1. Local network configuration (like ipconfig)")
    print("Host name        :", socket.gethostname())
    print("Local IP address :", local_ip_address())
    print("MAC address      :", mac_address())


def tcp_probe(host, port, timeout):
    """Try one TCP connect. Return (reachable, rtt_ms, detail)."""
    start = time.perf_counter()
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        sock.connect((host, port))
        rtt_ms = (time.perf_counter() - start) * 1000.0
        return True, rtt_ms, "port %d is open" % port
    except ConnectionRefusedError:
        # The host answered with "connection refused". This proves the host
        # is reachable, but the port is closed.
        rtt_ms = (time.perf_counter() - start) * 1000.0
        return True, rtt_ms, "host is up, port %d is closed" % port
    except socket.timeout:
        return False, None, "no reply (timeout)"
    except OSError as error:
        return False, None, "no reply (%s)" % error.strerror
    finally:
        sock.close()


def section_ping():
    show_title("2. Reachability test (like ping, TCP connect test)")
    for host, port in PING_TARGETS:
        print()
        print("Target: %s (port %d)" % (host, port))
        times = []
        last_detail = ""
        for i in range(1, PING_COUNT + 1):
            reachable, rtt_ms, detail = tcp_probe(host, port, PING_TIMEOUT)
            last_detail = detail
            if reachable:
                times.append(rtt_ms)
                print("  Reply %d: time=%.2f ms (%s)" % (i, rtt_ms, detail))
            else:
                print("  Reply %d: %s" % (i, detail))

        print("  Result:")
        if times:
            print("    %s is reachable." % host)
            print("    Replies: %d/%d  Min: %.2f ms  Avg: %.2f ms  Max: %.2f ms"
                  % (len(times), PING_COUNT, min(times),
                     sum(times) / len(times), max(times)))
            if "closed" in last_detail:
                print("    Note: no service listens on port %d, but the host"
                      " replied, so it is reachable." % port)
        else:
            print("    %s is NOT reachable." % host)


def section_nslookup():
    show_title("3. Name resolution (like nslookup)")
    for name in DNS_NAMES:
        print()
        print("Name: %s" % name)
        try:
            host_name, aliases, addresses = socket.gethostbyname_ex(name)
            print("  IPv4 address(es): %s" % ", ".join(addresses))
            if aliases:
                print("  Aliases         : %s" % ", ".join(aliases))
            print("  Result          : resolved to %d address(es)."
                  % len(addresses))
        except socket.gaierror:
            print("  Error: domain name could not be resolved.")

    print()
    print("Name: %s" % DNS_BAD_NAME)
    try:
        socket.gethostbyname_ex(DNS_BAD_NAME)
        print("  Result: resolved (unexpected).")
    except socket.gaierror as error:
        print("  Error: domain name could not be resolved (%s)." % error)


def section_traceroute():
    show_title("4. Route to the host (like tracert)")
    target = "google.com"

    if shutil.which("traceroute"):
        command = ["traceroute", "-n", "-w", "2", "-q", "1", target]
    elif shutil.which("tracert"):
        command = ["tracert", "-d", target]
    else:
        print("The traceroute command is not installed on this computer.")
        print("Traceroute is skipped. No route information is shown.")
        return

    print("Command: %s" % " ".join(command))
    print()
    try:
        result = subprocess.run(command, capture_output=True, text=True,
                                timeout=60)
        output = (result.stdout or "") + (result.stderr or "")
        print(output.strip() or "No output from traceroute.")
    except (subprocess.TimeoutExpired, OSError) as error:
        print("Traceroute could not finish:", error)


def main():
    print("Computer Networks Lab - Experiment 1")
    print("Network checks with Python (standard library only)")
    print("Date:", time.strftime("%Y-%m-%d %H:%M:%S"))
    print("Python:", sys.version.split()[0])

    section_local_config()
    section_ping()
    section_nslookup()
    section_traceroute()

    print()
    print("All checks finished.")


if __name__ == "__main__":
    main()
