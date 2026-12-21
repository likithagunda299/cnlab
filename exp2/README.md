# Experiment 2 - DNS Server and Client (TCP)

## Files

| File | Purpose |
| --- | --- |
| `dns_server.py` | DNS server on 127.0.0.1:5003. Resolves a domain name and sends back the IP addresses. |
| `dns_client.py` | DNS client. Sends one domain name to the server and shows the answer. |

## How to run

Open two terminals in this folder.

Terminal 1 (server):

```
python dns_server.py
```

Terminal 2 (client):

```
python dns_client.py
Enter domain name: google.com
```

Try a good domain (`google.com`) and a bad domain (`notadomain.invalidxyz`) to
see the normal reply and the error reply. Press `Ctrl+C` in the server
terminal to stop it.

## How it works

1. The server creates a TCP socket, binds it to `127.0.0.1:5003` and listens.
2. The client connects, reads a domain name from the keyboard and sends it.
3. The server receives the name and calls `socket.gethostbyname_ex(domain)`.
4. The server sends the IPv4 addresses back, or an error message if the name
   cannot be resolved.
5. The client prints the result and closes the connection.
