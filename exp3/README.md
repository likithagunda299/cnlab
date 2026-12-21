# Experiment 3 - UDP Server and Client

## Files

| File | Purpose |
| --- | --- |
| `udp_server.py` | UDP server on 127.0.0.1:12345. Prints each message and replies. |
| `udp_client.py` | UDP client. Sends messages until the user types `exit`. |

## How to run

Open two terminals in this folder.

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

Press `Ctrl+C` in the server terminal to stop it.

## How it works

1. The server creates a UDP socket (`SOCK_DGRAM`) and binds it to
   `127.0.0.1:12345`.
2. The client reads a message from the keyboard and sends it with `sendto()`.
3. The server receives the message and the client address with `recvfrom()`,
   prints them and sends back `Message received by UDP Server`.
4. The client prints the reply. When the user types `exit`, the client closes.
