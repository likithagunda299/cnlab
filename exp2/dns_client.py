"""Computer Networks Lab - Experiment 2: DNS client (TCP).

The client connects to the DNS server on 127.0.0.1:5003, asks the user for a
domain name and shows the IP addresses that the server sends back.

Run:  python dns_client.py
"""

import socket

HOST = "127.0.0.1"
PORT = 5003


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        # Connect to the DNS server.
        client_socket.connect((HOST, PORT))

        # Ask the user for a domain name.
        domain = input("Enter domain name: ").strip()

        # Send the domain name to the server.
        client_socket.sendall(domain.encode())

        # Receive the answer from the server.
        response = client_socket.recv(4096).decode()

        # Show the result.
        print("\nDNS Resolution Result:")
        print(response)
    except ConnectionRefusedError:
        print("Error: DNS server is not running.")
    except OSError as error:
        print("Network error:", error)
    finally:
        client_socket.close()


if __name__ == "__main__":
    main()
