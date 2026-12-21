"""Computer Networks Lab - Experiment 3: UDP server.

The server listens on 127.0.0.1:12345. It prints each message it receives,
shows the client address and sends back "Message received by UDP Server".

Run:  python udp_server.py
"""

import socket

HOST = "127.0.0.1"
PORT = 12345


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((HOST, PORT))

    print("UDP Server is running on %s:%d..." % (HOST, PORT))
    print("Waiting for client messages...")

    try:
        while True:
            # Receive the message and the client address.
            message, client_address = server_socket.recvfrom(1024)
            print("Client:", message.decode())
            print("Client Address:", client_address)

            # Prepare and send the reply.
            response = "Message received by UDP Server"
            server_socket.sendto(response.encode(), client_address)
    except KeyboardInterrupt:
        print("\nUDP Server stopped.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
