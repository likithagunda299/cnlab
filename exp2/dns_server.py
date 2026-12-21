"""Computer Networks Lab - Experiment 2: DNS server (TCP).

The server listens on 127.0.0.1:5003. For each client it reads one domain
name, resolves it with socket.gethostbyname_ex() and sends back the IPv4
addresses.

Run:  python dns_server.py
"""

import socket

HOST = "127.0.0.1"
PORT = 5003


def handle_client(client_socket):
    """Read one domain name from the client, resolve it and send the answer."""
    try:
        domain = client_socket.recv(1024).decode().strip()
        print("Received domain:", domain)

        if not domain:
            # Empty query: do not call the resolver.
            response = "Error: Invalid query received."
        else:
            # Resolve the domain name into IPv4 addresses.
            ip_addresses = socket.gethostbyname_ex(domain)[2]
            if ip_addresses:
                response = "IP Address(es): " + ", ".join(ip_addresses)
            else:
                response = "No IP address found."
    except socket.gaierror:
        response = "Error: Domain name could not be resolved."
    except UnicodeDecodeError:
        response = "Error: Invalid query received."

    # Send the result to the client.
    client_socket.sendall(response.encode())
    print("Response sent:", response)


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Allow the port to be reused right after the server stops.
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print("DNS Server is running on %s:%d..." % (HOST, PORT))
    print("Waiting for client connection...")

    try:
        while True:
            client_socket, address = server_socket.accept()
            print("Connected to:", address)
            try:
                handle_client(client_socket)
            finally:
                # Close only this client connection.
                client_socket.close()
    except KeyboardInterrupt:
        print("\nDNS Server stopped.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
