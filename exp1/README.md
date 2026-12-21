# Experiment 1 - Network Commands on Windows

## Files

| File | Purpose |
| --- | --- |
| `run_network_checks.bat` | Runs all 8 commands and saves output to `network_report.txt` |
| `network_checks.ps1` | Same checks in PowerShell, saves to `network_report.ps1.txt` |
| `sample_output.txt` | Example output (from the lab record) for reference |

## How to run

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
