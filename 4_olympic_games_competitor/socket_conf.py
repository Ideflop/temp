import socket
import struct
from olympic_games_registration_pb2 import Competitor, Registration, Date, StartTime, Contest

# Server configuration
REGISTRATION_DESK_IPV4_ADDR = "127.0.0.1"
REGISTRATION_DESK_PORT = 60000

# Create a socket and connect to the registration desk
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((REGISTRATION_DESK_IPV4_ADDR, REGISTRATION_DESK_PORT))
    print(f"Connected to registration desk at {REGISTRATION_DESK_IPV4_ADDR}:{REGISTRATION_DESK_PORT}")

    # Create the competitor message
    competitor = Competitor()
    competitor.lastname = "Fix"
    competitor.firstname = "John"
    competitor.birth_date.year = 1980
    competitor.birth_date.month = 7
    competitor.birth_date.day = 12

    # Serialize the competitor message
    competitor_data = competitor.SerializeToString()
    competitor_size = struct.pack('!I', len(competitor_data))

    # Send the competitor message size and data
    s.send(competitor_size)
    s.send(competitor_data)
    print("Sent competitor message")

    # Receive the registration message size
    data = s.recv(struct.calcsize('!I'))
    if not data:
        print("No data received")
        exit(1)
    registration_size = struct.unpack('!I', data)[0]

    # Receive the registration message data
    data = s.recv(registration_size)
    if not data:
        print("No data received")
        exit(1)

    # Deserialize the registration message
    registration = Registration()
    registration.ParseFromString(data)
    print(f"Registration received: {registration}")

    # Extract the required information
    bib_number = registration.bib_number
    contests = registration.contest

    # Find the contest with the latest date
    latest_contest = max(contests, key=lambda contest: (contest.date.year, contest.date.month, contest.date.day))

    # Get the first starting contest (assuming it's the first one in the list)
    first_contest = contests[0]

    print(f"Bib number: {bib_number}")
    print(f"First starting contest: {first_contest.name}")
    print(f"Start hour of the contest with the latest date: {latest_contest.start_time.hour}:{latest_contest.start_time.minute}")

