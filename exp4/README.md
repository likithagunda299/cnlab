# Experiment 4 - TCP File Transfer (Server and Client)

## Files

| File | Purpose |
| --- | --- |
| `tcp_file_server.py` | TCP file server on 0.0.0.0:5003. Reads the file from the client and saves it in `received_files`. |
| `tcp_file_client.py` | TCP file client. Sends one file to the server and prints the reply. |
| `sample_output.txt` | Real output of one transfer (server on the left, client on the right). |

## How to run

Open two terminals in this folder.

Terminal 1 (server):

```
python tcp_file_server.py
```

Terminal 2 (client):

```
python tcp_file_client.py
Enter the full path of the file to send: C:\Users\student\Documents\sample.txt
```

In the Linux lab, use a full path like `/home/student/LinuxLab/sample.txt`.

What the server prints:

```
TCP File Server is running on 0.0.0.0:5003...
Waiting for client connection...
Connected to: ('127.0.0.1', 57384)
Received sample.txt (57 bytes)
```

What the client prints:

```
Connected to server 127.0.0.1:5003
Server: File received successfully
File transfer completed.
```

After the transfer, the file is in the `received_files` folder (the server
creates this folder). Press `Ctrl+C` in the server terminal to stop it.

## How it works

1. The server creates a TCP socket, binds it to `0.0.0.0:5003` and listens.
2. The client asks for the full path of a file and checks that the file exists.
3. The client sends a header:
   - 2-byte file name length (`struct` format `!H`),
   - the file name bytes,
   - 8-byte file size (`struct` format `!Q`).
4. The client sends the file contents in blocks of 4096 bytes.
5. The server reads the header, takes only the file name with
   `os.path.basename()` (so a name like `../../etc/passwd` is saved as
   `passwd` inside `received_files`) and reads the file in blocks of 4096 bytes.
6. The server prints `Received <name> (<size> bytes)` and sends back
   `File received successfully`. The client prints `Server: File received
   successfully` and `File transfer completed.`

Python 3 is needed. No extra packages are needed.
