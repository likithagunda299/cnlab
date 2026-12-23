"""Computer Networks Lab - Experiment 5: TCP echo client.

The client connects to the echo server on 127.0.0.1:12398. It reads a message
from the keyboard, sends it, prints the echo from the server and stops when the
user types "exit".

Run:  python echo_client.py
"""

import socket

HOST = "127.0.0.1"
PORT = 12398
BUFFER_SIZE = 1024
STUDENT = "Likitha Gunda - 25MVCSDR0116"


def main():
    print(STUDENT)
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect((HOST, PORT))
    except ConnectionRefusedError:
        print("Error: echo server is not running.")
        client_socket.close()
        return

    print("Connected to echo server %s:%d" % (HOST, PORT))
    with client_socket:
        while True:
            try:
                message = input("Enter message: ").strip()
            except EOFError:
                break
            if not message:
                continue

            client_socket.sendall(message.encode("utf-8"))
            reply = client_socket.recv(BUFFER_SIZE)
            if not reply:
                print("Server closed the connection.")
                break
            print("Echo from Server:", reply.decode("utf-8", errors="replace"))

            if message == "exit":
                break

    print("Connection closed.")


if __name__ == "__main__":
    main()
