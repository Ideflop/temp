import struct
import socket

one_uint_struct_format = '!I'
one_uint_nb_bytes = struct.calcsize(one_uint_struct_format)
server_address = 'localhost'
server_port = 60000

# Create a TCP socket
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    # Connect to the server
    s.connect((server_address, server_port))
    print(f"Connected to {server_address}:{server_port}")
    
    # Send the number of tickets to buy (2)
    num_tickets = 2
    s.send(struct.pack(one_uint_struct_format, num_tickets))
    print(f"Sent number of tickets to buy: {num_tickets}")
    
    # Receive the global price
    data = s.recv(one_uint_nb_bytes)
    if not data:
        print("No data received")
        exit(1)
    global_price = struct.unpack(one_uint_struct_format, data)[0]
    print(f"Global price for {num_tickets} tickets: {global_price}")
    
    # Send the global price back to the server
    s.send(struct.pack(one_uint_struct_format, global_price))
    print(f"Sent back the global price: {global_price}")
    
    # Receive the booking number
    data = s.recv(one_uint_nb_bytes)
    if not data:
        print("No data received")
        exit(1)
    booking_number = struct.unpack(one_uint_struct_format, data)[0]
    print(f"Booking number: {booking_number}")

