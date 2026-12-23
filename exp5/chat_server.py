"""Computer Networks Lab - Experiment 5: TCP chat server.

The server listens on 127.0.0.1:12398. It receives a message from the client,
prints it, reads a reply from the server keyboard and sends the reply back.
It stops when the client sends "exit" or the user types "exit".

Run:  python chat_server.py
"""

import socket

HOST = "127.0.0.1"
PORT = 12398
BUFFER_SIZE = 1024
STUDENT = "Likitha Gunda - 25MVCSDR0116"


def main():
    print(STUDENT)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Allow the port to be reused right after the server stops.
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(1)

    print("Chat Server is running on %s:%d..." % (HOST, PORT))
    print("Waiting for client connection...")

    try:
        client_socket, address = server_socket.accept()
        print("Connected to:", address)
        with client_socket:
            while True:
                data = client_socket.recv(BUFFER_SIZE)
                if not data:
                    print("Client closed the connection.")
                    break
                message = data.decode("utf-8", errors="replace")
                print("Client:", message)
                if message.strip() == "exit":
                    print("Chat server stopped.")
                    break

                reply = input("Server: ")
                client_socket.sendall(reply.encode("utf-8"))
                if reply.strip() == "exit":
                    print("Chat server stopped.")
                    break
    except (EOFError, KeyboardInterrupt):
        print("\nChat server stopped.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
