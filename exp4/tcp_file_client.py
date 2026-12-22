"""Computer Networks Lab - Experiment 4: TCP file transfer client.

The client connects to the file server on 127.0.0.1:5003, asks for the full
path of a file, sends the header (2-byte file name length, file name bytes,
8-byte file size) and then the file contents in blocks of 4096 bytes. Finally
it prints the reply from the server.

Run:  python tcp_file_client.py
"""

import os
import socket
import struct

HOST = "127.0.0.1"
PORT = 5003
BLOCK_SIZE = 4096


def main():
    file_path = input("Enter the full path of the file to send: ").strip().strip('"')
    if not file_path or not os.path.isfile(file_path):
        print("Error: file not found:", file_path)
        return

    file_name = os.path.basename(file_path)
    name_bytes = file_name.encode("utf-8")
    if len(name_bytes) > 65535:
        print("Error: file name is too long.")
        return
    file_size = os.path.getsize(file_path)

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        # Connect to the file server.
        client_socket.connect((HOST, PORT))
        print("Connected to server %s:%d" % (HOST, PORT))

        # Send the header: 2-byte name length, file name, 8-byte file size.
        client_socket.sendall(struct.pack("!H", len(name_bytes)))
        client_socket.sendall(name_bytes)
        client_socket.sendall(struct.pack("!Q", file_size))

        # Send the file contents in blocks of 4096 bytes.
        sent = 0
        with open(file_path, "rb") as file:
            while True:
                block = file.read(BLOCK_SIZE)
                if not block:
                    break
                client_socket.sendall(block)
                sent += len(block)

        # Show the reply from the server.
        reply = client_socket.recv(1024).decode("utf-8", errors="replace")
        print("Server:", reply)
        if sent == file_size:
            print("File transfer completed.")
        else:
            print("File transfer incomplete: sent %d of %d bytes." % (sent, file_size))
    except ConnectionRefusedError:
        print("Error: file server is not running.")
    except OSError as error:
        print("Network error:", error)
    finally:
        client_socket.close()


if __name__ == "__main__":
    main()
