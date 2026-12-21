# Computer Networks Lab

NAME OF THE STUDENT: Likitha Gunda
ROLL NO: 25MVCSDR0116
YEAR & SEMESTER: II-II
SECTION: A
SUBJECT NAME: COMPUTER NETWORKS LAB
GITHUB LINK: https://github.com/likithagunda299

## Experiments

| Folder | Experiment | Main files |
| --- | --- | --- |
| `exp1` | Network commands on Windows | `run_network_checks.bat`, `network_checks.ps1` |
| `exp2` | DNS server and client (TCP, port 5003) | `dns_server.py`, `dns_client.py` |
| `exp3` | UDP server and client (port 12345) | `udp_server.py`, `udp_client.py` |

## How to run

### Exp 1 - network commands on Windows

Open Command Prompt in the `exp1` folder and run:

```
run_network_checks.bat
```

The script runs `ipconfig`, `ipconfig /all`, `ping`, `nslookup`, `tracert` and
`getmac`. It saves all output to `network_report.txt`.

PowerShell version (optional):

```
powershell -ExecutionPolicy Bypass -File network_checks.ps1
```

### Exp 2 - DNS server and client

Open two terminals in the `exp2` folder.

Terminal 1 (server):

```
python dns_server.py
```

Terminal 2 (client):

```
python dns_client.py
Enter domain name: google.com
```

Type `Ctrl+C` in the server terminal to stop it.

### Exp 3 - UDP server and client

Open two terminals in the `exp3` folder.

Terminal 1 (server):

```
python udp_server.py
```

Terminal 2 (client):

```
python udp_client.py
Enter message (exit to quit): hello
Server Response: Message received by UDP Server
Enter message (exit to quit): exit
```

Type `Ctrl+C` in the server terminal to stop it.

Python 3 is needed for Exp 2 and Exp 3. No extra packages are needed.
