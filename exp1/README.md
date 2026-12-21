# Experiment 1 - Network Commands on Windows

## Files

| File | Purpose |
| --- | --- |
| `network_toolkit.py` | Python program (standard library only). Does the checks in code and prints real results |
| `run_network_checks.bat` | Runs all 8 Windows commands and saves output to `network_report.txt` |
| `network_checks.ps1` | Same checks in PowerShell, saves to `network_report.ps1.txt` |
| `sample_output.txt` | Example output (from the lab record) for reference |

## How to run (Python, works on any computer)

Python 3 is needed. No extra packages are needed.

```
python network_toolkit.py
```

Or, on Linux and macOS:

```
python3 network_toolkit.py
```

The program prints four sections:

1. Local network configuration: host name, local IP address and MAC address
   (like `ipconfig` and `getmac`).
2. Reachability test: sends a TCP connect test to `127.0.0.1` and `8.8.8.8`
   on port 53, three times each, and prints the round-trip time for each
   reply (like `ping`).
3. Name resolution: resolves `google.com` and `wikipedia.org` with
   `socket.gethostbyname_ex` and prints all IPv4 addresses. It also tries
   `notadomain.invalidxyz` to show the error message (like `nslookup`).
4. Route to `google.com`: runs the system `traceroute` (or `tracert`) command
   if it is installed. If the command is not installed, the program says
   that traceroute is skipped.

Example output on this Linux machine:

```
Host name        : <your computer name>
Local IP address : 10.0.0.5
MAC address      : 02-42-AC-11-00-02
...
Target: 127.0.0.1 (port 53)
  Reply 1: time=0.05 ms (host is up, port 53 is closed)
  Result:
    127.0.0.1 is reachable.
...
Name: google.com
  IPv4 address(es): 142.251.33.206
...
The traceroute command is not installed on this computer.
Traceroute is skipped. No route information is shown.
```

## How to run (Windows batch file)

Open Command Prompt in this folder and run:

```
run_network_checks.bat
```

The script prints the output on screen and writes it to `network_report.txt`.
Open that file to see the full result.

PowerShell version (optional): open PowerShell in this folder and run:

```
powershell -File network_checks.ps1
```

If Windows blocks the script, open it in Notepad and run its commands by hand,
or right-click the file and choose "Run with PowerShell".

The `.bat` and `.ps1` files run the real Windows commands (`ipconfig`, `ping`,
`nslookup`, `tracert`, `getmac`). They are extra options. Use
`network_toolkit.py` if you want the same checks in Python code.

## What each command does

| Command | What it does |
| --- | --- |
| `ipconfig` | Shows the basic IP settings of each network adapter: IPv4 address, subnet mask and default gateway. |
| `ipconfig /all` | Shows full details: host name, physical (MAC) address, DNS servers, DHCP status and lease times. |
| `ping 127.0.0.1` | Tests the local loopback address. If this works, the TCP/IP stack on the PC is working. |
| `ping 192.168.1.1` | Tests the local network. This address is usually the home router (default gateway). |
| `ping 8.8.8.8` | Tests the internet connection to Google's public DNS server by IP address. |
| `nslookup google.com` | Asks the DNS server for the IP address of `google.com`. This tests name resolution. |
| `tracert google.com` | Shows every router (hop) on the path to Google, with the time taken for each hop. |
| `getmac` | Shows the physical (MAC) address and transport name of each network adapter. |

## Sample output (short form)

```
> ipconfig
Windows IP Configuration
Ethernet adapter Ethernet:
   IPv4 Address. . . . . . . . . . . : 192.168.1.10
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . . . : 192.168.1.1

> ping 127.0.0.1
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128

> ping 8.8.8.8
Reply from 8.8.8.8: bytes=32 time=18ms TTL=117

> nslookup google.com
Server:  dns.google
Address:  8.8.8.8
Name:    google.com
Addresses:  142.250.192.46

> getmac
Physical Address    Transport Name
=================== =========================================================
00-11-22-33-44-55   \Device\Tcpip_{...}
```

Note: the real output depends on the PC and the network. Use the output from
your own PC for the lab record.
