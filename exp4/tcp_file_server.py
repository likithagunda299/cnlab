"""Computer Networks Lab - Experiment 4: TCP file transfer server.

The server listens on 0.0.0.0:5003. For each client it reads a small header
(2-byte file name length, file name bytes, 8-byte file size) and then the
file contents in blocks of 4096 bytes. The file is saved in the
received_files folder.

Run:  python tcp_file_server.py
"""

import os
import socket
import struct

HOST = "0.0.0.0"
PORT = 5003
BLOCK_SIZE = 4096
RECEIVED_DIR = "received_files"


def recv_exact(sock, size):
    """Read exactly size bytes from the socket. Return None if the peer closes."""
    data = b""
    while len(data) < size:
        chunk = sock.recv(size - len(data))
        if not chunk:
            return None
        data += chunk
    return data


def receive_file(client_socket):
    """Read one file from the client, save it and send the reply."""
    # 1. File name length: 2 bytes, unsigned short, network byte order.
    raw_length = recv_exact(client_socket, 2)
    if raw_length is None:
        print("Client closed the connection before sending the file name length.")
        return
    name_length = struct.unpack("!H", raw_length)[0]

    # 2. File name bytes.
    raw_name = recv_exact(client_socket, name_length)
    if raw_name is None:
        print("Client closed the connection before sending the file name.")
        return
    # os.path.basename removes any folder part, so a name like
    # "../../etc/passwd" is saved as "passwd" inside received_files.
    file_name = os.path.basename(raw_name.decode("utf-8", errors="replace"))
    if not file_name or file_name in (".", ".."):
        print("Rejected a file with an invalid name.")
        client_socket.sendall(b"Error: invalid file name")
        return

    # 3. File size: 8 bytes, unsigned long long, network byte order.
    raw_size = recv_exact(client_socket, 8)
    if raw_size is None:
        print("Client closed the connection before sending the file size.")
        return
    file_size = struct.unpack("!Q", raw_size)[0]

    # 4. File contents in blocks of 4096 bytes.
    os.makedirs(RECEIVED_DIR, exist_ok=True)
    save_path = os.path.join(RECEIVED_DIR, file_name)
    received = 0
    with open(save_path, "wb") as file:
        while received < file_size:
            block = client_socket.recv(min(BLOCK_SIZE, file_size - received))
            if not block:
                break
            file.write(block)
            received += len(block)

    # 5. Check the whole file arrived, then reply.
    if received != file_size:
        print("Incomplete transfer for %s: got %d of %d bytes."
              % (file_name, received, file_size))
        client_socket.sendall(b"Error: incomplete transfer")
        return

    print("Received %s (%d bytes)" % (file_name, file_size))
    client_socket.sendall(b"File received successfully")


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Allow the port to be reused right after the server stops.
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    print("TCP File Server is running on %s:%d..." % (HOST, PORT))
    print("Waiting for client connection...")

    try:
        while True:
            client_socket, address = server_socket.accept()
            print("Connected to:", address)
            try:
                receive_file(client_socket)
            except OSError as error:
                print("Transfer error:", error)
            finally:
                # Close only this client connection.
                client_socket.close()
    except KeyboardInterrupt:
        print("\nTCP File Server stopped.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()
