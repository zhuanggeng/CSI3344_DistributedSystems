import socket

def taxCalculator(taxableIncome):
    if 0 <= taxableIncome <= 18200:
        tax = 0
    elif 18201 <= taxableIncome <= 45000:
        tax = (taxableIncome - 18200) * 0.19
    elif 45001 <= taxableIncome <= 120000:
        tax = (taxableIncome - 45000) * 0.325 + 5092
    elif 120001 <= taxableIncome <= 180000:
        tax = (taxableIncome - 45000) * 0.37 + 29467
    elif taxableIncome >= 180001:
        tax = (taxableIncome - 180000) * 0.45 + 51667
    else:
        return -1
    return tax

def surcharges(taxableIncome):
    if 0 <=taxableIncome <= 90000:
        fee = 0
    elif 90001 <= taxableIncome <= 105000:
        fee = taxableIncome * 0.01
    elif 105001 <= taxableIncome <= 140000:
        fee = taxableIncome * 0.125
    elif taxableIncome >= 140001:
        fee = taxableIncome * 0.15
    else:
        return -1
    return fee

def taxEstimate(dataList):
   annualIncome = 0
   annualTaxWithHolding = 0
   tax = 0
   medicareLevy = 0
   medicareLevySurcharges = 0
   count = 1
   for i in dataList[2:-1]:
       if count % 2 == 1:
           annualIncome += float(i)
       else:
           annualTaxWithHolding += float(i) 
       count += 1
   #print(annualIncome,annualTaxWithHolding) 
   tax = taxCalculator(annualIncome)
   medicareLevy = annualIncome * 0.02
   netIncome = annualIncome - annualTaxWithHolding
   if dataList[-1] == 'N':
       medicareLevySurcharges = surcharges(annualIncome)
   taxEstimate = annualIncome - netIncome - tax - medicareLevy - medicareLevySurcharges
   return annualIncome,annualTaxWithHolding,netIncome,taxEstimate

# Create a TCP/IP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to the port
server_address = ('localhost', 10000)
print ('starting up on %s port %s' % server_address)
sock.bind(server_address)

# Listen for incoming connections
sock.listen(1)
while True:
    response = ""
    # Wait for a connection
    print ( 'waiting for a connection')
    connection, client_address = sock.accept()
    # received = ""
    try:
        print ( 'client connected:', client_address)
        data = connection.recv(4096)
        data = data.decode()
        
        dataList = data.split(',')
        print("Received data from client -> ", dataList)
        print(dataList)
        if dataList[0] == 'T':
            message2=dataList[2]
            sock2 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

            # Connect the socket to the port where the server is listening
            server_address2 = ('localhost', 30000)
            print ('connecting to %s port %s' % server_address2)
            sock2.connect(server_address2)
            try:
                # print ( 'Sending "%s"' % message)
                sock2.sendall(message2.encode())
                #Receive response from server
                response = sock2.recv(4096)
                response = response.decode()
                responseList = response.split(' ')
                if responseList[0] != dataList[2]:
                    response = "The TFN entered does not exist..."
                elif responseList[1] != dataList[1] or responseList[2] != dataList[3] \
                    or responseList[3] != dataList[4] or responseList[4] != dataList[5]:
                    response = "The given information does not correct..."
                else:
                    response = "<" + responseList[1]  + ">, "+ "<" + responseList[0] + ">, " + \
                     "<" + responseList[5] + ">, " "<" + responseList[6] + ">, " \
                + "<" + responseList[7]  + ">, " + "<" + responseList[8]  + ">"

                connection.sendall(response.encode())
            finally:
                sock2.close()
        else:
            result = taxEstimate(dataList)
            response = "<" + dataList[1] + ">, " + "No TFN, " + "<" + str(result[0]) + ">, " + \
            "<" + str(result[1]) + ">, " "<" + str(result[2]) + ">, " \
                + "<" + str(result[3]) + ">"
            connection.sendall(response.encode())
    finally:
        connection.close()
