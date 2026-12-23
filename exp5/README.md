# Experiment 5 - TCP Echo and Chat (Server and Client)

All four programs use the address `127.0.0.1` and port `12398`. When each
program starts, it prints the student name line `Likitha Gunda - 25MVCSDR0116`.

## Files

| File | Purpose |
| --- | --- |
| `echo_server.py` | TCP echo server on 127.0.0.1:12398. Sends each message back to the client. |
| `echo_client.py` | TCP echo client. Sends messages and prints the echo from the server. |
| `chat_server.py` | TCP chat server on 127.0.0.1:12398. Prints the client message and sends a reply typed at the server keyboard. |
| `chat_client.py` | TCP chat client. Sends messages and prints the reply from the server. |
| `sample_output.txt` | Real output of the four programs. |

## How to run the echo pair

Open two terminals in this folder.

Terminal 1 (echo server):

```
python echo_server.py
```

Terminal 2 (echo client):

```
python echo_client.py
```

What the echo server prints:

```
Likitha Gunda - 25MVCSDR0116
Echo Server is running on 127.0.0.1:12398...
Waiting for client connection...
Connected to: ('127.0.0.1', 52123)
Client: Hello Likitha
Client: exit
Echo server stopped.
```

What the echo client prints:

```
Likitha Gunda - 25MVCSDR0116
Connected to echo server 127.0.0.1:12398
Enter message: Hello Likitha
Echo from Server: Hello Likitha
Enter message: exit
Echo from Server: exit
Connection closed.
```

Type `exit` to stop both programs. The echo server also stops when the client
closes the connection.

## How to run the chat pair

Open two terminals in this folder.

Terminal 1 (chat server):

```
python chat_server.py
```

Terminal 2 (chat client):

```
python chat_client.py
```

The client types a message at `Client: `. The server prints it, then asks for a
reply at `Server: `. The reply goes back to the client.

What the chat server prints:

```
Likitha Gunda - 25MVCSDR0116
Chat Server is running on 127.0.0.1:12398...
Waiting for client connection...
Connected to: ('127.0.0.1', 46538)
Client: Hello Server
Server: Hello Likitha, I am the chat server.
Client: exit
Chat server stopped.
```

What the chat client prints:

```
Likitha Gunda - 25MVCSDR0116
Connected to chat server 127.0.0.1:12398
Client: Hello Server
Server: Hello Likitha, I am the chat server.
Client: exit
Chat closed.
Connection closed.
```

Type `exit` in the client to stop both programs. The server can also stop the
chat by sending `exit` as its reply.

## How it works

1. The server creates a TCP socket, binds it to `127.0.0.1:12398` and listens.
2. The client creates a TCP socket and connects to `127.0.0.1:12398`.
3. Echo server: it reads up to 1024 bytes with `recv(1024)`, prints the message
   and sends the same bytes back with `sendall()`. It stops when the message is
   `exit`.
4. Echo client: it sends each message typed at `Enter message: ` and prints
   `Echo from Server: <reply>`. It stops when the message is `exit`.
5. Chat server: it prints `Client: <message>`, reads a reply typed at
   `Server: ` and sends the reply back. It stops when the message or the reply
   is `exit`.
6. Chat client: it sends each message typed at `Client: ` and prints
   `Server: <reply>`. It stops when the message or the reply is `exit`.

Python 3 is needed for all four programs. No extra packages are needed.
