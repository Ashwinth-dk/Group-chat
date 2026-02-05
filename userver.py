import socket
import threading
import time

def start_udp_server():
    # Initialize the UDP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(('0.0.0.0', 12345))  # Listening on all interfaces

    print("UDP Server started and listening on port 12345...")
    clients = set()  # Set to track unique client addresses

    def handle_client():
        while True:
            try:
                # Receive a message and the client's address
                message, client_address = server_socket.recvfrom(1024)
                
                # Add client address to the clients set if not already present
                if client_address not in clients:
                    print(f"New client connected: {client_address}")
                    clients.add(client_address)
                
                print(f"Received message from {client_address}: {message.decode()}")

                # Broadcast the message to all clients except the sender
                for client in list(clients):
                    if client != client_address:
                        try:
                            server_socket.sendto(message, client)
                            print(f"Broadcasted message to {client}")
                        except Exception as e:
                            print(f"Failed to send message to {client}: {e}")
                            clients.remove(client)  # Remove unreachable clients
            except Exception as e:
                print(f"Error receiving or broadcasting message: {e}")
                continue

    # Start a thread to handle client messages
    threading.Thread(target=handle_client, daemon=True).start()

    # Keep the server running
    try:
        while True:
            time.sleep(1)  # Idle the main thread to prevent CPU overuse
    except KeyboardInterrupt:
        print("Server shutting down...")

if __name__ == "__main__":
    start_udp_server()
