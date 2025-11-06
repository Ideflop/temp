import struct
import socket

one_uint_struct_format = '!I'
one_uint_nb_bytes = struct.calcsize(one_uint_struct_format)
server_address = 'localhost'
server_port = 60000

# Create a TCP socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    # Bind the socket to the address and port
    s.bind((server_address, server_port))
    # Listen for incoming connections
    s.listen()
    print(f"Server is listening on {server_address}:{server_port}")
    
    # Accept a connection
    conn, addr = s.accept()
    with conn:
        print(f"Connected by {addr}")
        
        # Receive the number of players
        data = conn.recv(one_uint_nb_bytes)
        if not data:
            print("No data received")
            exit(1)
        
        # Unpack the number of players
        num_players = struct.unpack(one_uint_struct_format, data)[0]
        print(f"Number of players: {num_players}")
        
        best_score = 0
        best_rank = 0
        
        # Receive each player's score
        for rank in range(1, num_players + 1):
            data = conn.recv(one_uint_nb_bytes)
            if not data:
                print(f"Error receiving data for player {rank}")
                break
            
            score = struct.unpack(one_uint_struct_format, data)[0]
            print(f"Player {rank} score: {score}")
            
            # Check if this is the best score so far
            if score > best_score:
                best_score = score
                best_rank = rank
        
        print(f"Best score: {best_score} by player rank {best_rank}")

