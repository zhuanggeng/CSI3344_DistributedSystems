import socket

dataArray = [
    ['100000001','3001', 'Tom', 'Smith','tsmith@tmail.com', '81000.00', '3000.00', '78000','-18412.00'],
    ['100000002','3002', 'Mike', 'Timberlake','mtimberlake@tmail.com','100000.00', '8000','92000', '-25967.00'],
    ['100000003','3003', 'Fernando', 'Nguyen','fnguyen@tmail.com', '61000', '5500', '56000', '-11512'],
    ['100000004','3004', 'Janey', 'Bennett','jbennett@tmail.com', '34000', '3300', '30700','-3682'],
    ['100000005','3005', 'Sean', 'Harrison','sharrison@tmail.com', '10000', '1200','8800', '200']
]
# Create a TCP/IP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to the port
server_address = ('localhost', 30000)
print ('starting up on %s port %s' % server_address)
sock.bind(server_address)

# Listen for incoming connections
sock.listen(1)

while True:
    # Wait for a connection
    print ( 'waiting for a connection')
    connection, client_address = sock.accept()

    try:
        print ( 'client connected:', client_address)
        data = connection.recv(4096)
        data = data.decode()
        print("Received data from server 1 -> ", data)
        response = "1"
        for i in dataArray:
            if i[0] == data:
                response = ' '.join(i)
                print(response)
                break

        connection.sendall(response.encode())
    finally:
        connection.close()