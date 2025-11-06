import struct
import socket

one_uint_struct_format = '!I'
whisper_address = 'localhost'
whisper_port = 60000
vault_address = 'localhost'
vault_port = 60001

# Create a TCP socket for the server
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((whisper_address, whisper_port))
    server_socket.listen()
    print(f"Server is listening on {whisper_address}:{whisper_port}")
    
    # Accept a connection from password_whisperer
    conn, addr = server_socket.accept()
    with conn:
        print(f"Connected by {addr}")
        
        # Receive the length of the password
        data = conn.recv(struct.calcsize(one_uint_struct_format))
        if not data:
            print("No data received from password_whisperer")
            exit(1)
        password_length = struct.unpack(one_uint_struct_format, data)[0]
        print(f"Password length: {password_length}")
        
        # Receive the password bytes
        password = conn.recv(password_length).decode('ascii')
        print(f"Password: {password}")
        
        # Connect to the vault server
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as vault_socket:
            vault_socket.connect((vault_address, vault_port))
            print(f"Connected to vault at {vault_address}:{vault_port}")
            
            # Send the password length to the vault
            vault_socket.send(struct.pack(one_uint_struct_format, password_length))
            
            # Send the password bytes to the vault
            vault_socket.send(password.encode('ascii'))
            
            # Receive the treasure value from the vault
            data = vault_socket.recv(struct.calcsize(one_uint_struct_format))
            if not data:
                print("No data received from vault")
                exit(1)
            treasure_value = struct.unpack(one_uint_struct_format, data)[0]
            print(f"Treasure value: {treasure_value}")

