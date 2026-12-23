"""Computer Networks Lab - Experiment 5: TCP chat client.

The client connects to the chat server on 127.0.0.1:12398. It reads a message
from the keyboard, sends it, prints the reply from the server and stops when
the user types "exit" or the server sends "exit".

Run:  python chat_client.py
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
        print("Error: chat server is not running.")
        client_socket.close()
        return

    print("Connected to chat server %s:%d" % (HOST, PORT))
    with client_socket:
        while True:
            try:
                message = input("Client: ").strip()
            except EOFError:
                break
            if not message:
                continue

            client_socket.sendall(message.encode("utf-8"))
            if message == "exit":
                print("Chat closed.")
                break

            reply = client_socket.recv(BUFFER_SIZE)
            if not reply:
                print("Server closed the connection.")
                break
            reply_text = reply.decode("utf-8", errors="replace")
            print("Server:", reply_text)

            if reply_text.strip() == "exit":
                print("Chat closed.")
                break

    print("Connection closed.")


if __name__ == "__main__":
    main()
