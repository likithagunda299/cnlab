"""Computer Networks Lab - Experiment 3: UDP client.

The client sends a message to the UDP server on 127.0.0.1:12345 and prints
the reply. Type "exit" to stop the client.

Run:  python udp_client.py
"""

import socket

HOST = "127.0.0.1"
PORT = 12345


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    print("UDP Client started. Server is %s:%d" % (HOST, PORT))

    try:
        while True:
            message = input("Enter message (exit to quit): ")

            # Stop the client when the user types exit.
            if message.lower() == "exit":
                print("Client closed.")
                break

            # Send the message to the server.
            client_socket.sendto(message.encode(), (HOST, PORT))

            # Receive the server reply.
            response, server = client_socket.recvfrom(1024)
            print("Server Response:", response.decode())
    except KeyboardInterrupt:
        print("\nClient closed.")
    finally:
        client_socket.close()


if __name__ == "__main__":
    main()
