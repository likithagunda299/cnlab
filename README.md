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
| `exp1` | Network commands (ipconfig, ping, nslookup, traceroute) | `network_toolkit.py` (Python), `run_network_checks.bat`, `network_checks.ps1` |
| `exp2` | DNS server and client (TCP, port 5003) | `dns_server.py`, `dns_client.py` |
| `exp3` | UDP server and client (port 12345) | `udp_server.py`, `udp_client.py` |
| `exp4` | TCP file transfer (port 5003) | `tcp_file_server.py`, `tcp_file_client.py` |
| `exp5` | TCP echo and chat (port 12398) | `echo_server.py`, `echo_client.py`, `chat_server.py`, `chat_client.py` |
| `exp6` | Distance Vector (Bellman-Ford) and Link State (Dijkstra) routing | `Bellman.py`, `dijkstra.py` |

## How to run

### Exp 1 - network commands

Python program in the `exp1` folder (works on any computer, Python 3 only):

```
python network_toolkit.py
```

The program does the checks in code and prints real results:

- Local network configuration: host name, local IP address and MAC address.
- Reachability test: TCP connect test to `127.0.0.1` and `8.8.8.8` on port 53,
  with round-trip time for each reply.
- Name resolution: all IPv4 addresses for `google.com` and `wikipedia.org`,
  and a clear error for a bad domain name.
- Route to `google.com`: runs the system `traceroute` command if it is
  installed. If not, the program says that traceroute is skipped.

Windows batch file (extra option). Open Command Prompt in the `exp1` folder
and run:

```
run_network_checks.bat
```

The script runs `ipconfig`, `ipconfig /all`, `ping`, `nslookup`, `tracert` and
`getmac`. It saves all output to `network_report.txt`.

PowerShell version (extra option):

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

### Exp 6 - Distance Vector and Link State routing

Open one terminal in the `exp6` folder.

```
python Bellman.py
Enter source node (A-G): A

python dijkstra.py
Enter source node (A-G): A
```

See `exp6/README.md` for the sample output.

Python 3 is needed for all experiments. No extra packages are needed.
