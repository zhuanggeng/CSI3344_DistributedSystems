import socket
#This function will be used to check user input.
def inputValidationYNOnly(message):
    while True:
        hasTFN = input(message).lower()
        if hasTFN ==  'y':
            return 'T'
        elif hasTFN == 'n':
            return 'N'
        else:
            print("This filed must be 'y' for yes or 'n' for no.")
#This function ensures that the user input must be digits.
def digitsOnly(message,length=0):
    while True:
        userInput = input(message)
        if length > 0:
            if userInput.isdigit() and len(userInput) == length:
                return userInput
            else:
                print("This field must be a 9-digits number.")
        else:
            if userInput.isdigit():
                return userInput
            else:
                print("This field must be integers only.")
#This function will be used to check user input of biweekly tax income and tax with holding.
def taxIncomeAndTaxWithHolding(message):
    while True:
        try:
            userInput = input(message)
            if userInput.lower() == 'b':
                 return userInput
            number1, number2 = map(float, userInput.split(','))
            if number1 < number2:
                print("tax withholding should not be greater than tax income.")
                continue
            return number1, number2
        except ValueError:
            print("Please enter (or 'b' to exit).")

# Create a TCP/IP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect the socket to the port where the server is listening
server_address = ('localhost', 10000)
print ('connecting to %s port %s' % server_address)
sock.connect(server_address)

try:
    temp = []
    message = ""
    hasTFN = inputValidationYNOnly("Do you have a TFN number? (y/n) ")
    temp.append(hasTFN)

    if hasTFN == 'T':
        personID = digitsOnly("Please enter your person ID: ")
        TFNNumber = digitsOnly("Please enter your TFN number: ", 9)
        firstName = input("Please enter your first name: ")
        lastName = input("Please enter your last name: ")
        email = input("Please enter your email address: ")
        temp.append(personID)
        temp.append(TFNNumber)
        temp.append(firstName)
        temp.append(lastName)
        temp.append(email)

    else:
        personID = digitsOnly("Please enter your person ID: ")
        temp.append(personID)
        for i in range(26):
            netWageAndTaxWithHolding = taxIncomeAndTaxWithHolding("Please enter your biweekly net-wages and biweekly tax with holding separated by a comma (or 'b' to exit): ")
            if netWageAndTaxWithHolding == 'b':
                break
            else:
                for i in netWageAndTaxWithHolding:
                    temp.append(str(i))
        hasPHIC = inputValidationYNOnly("Do you have a Private Health Insurance Cover (PHIC)? ")
        temp.append(hasPHIC)

    # message = message.strip("'")
    print(message)
    
    message = ','.join(temp)
    # print ( 'Sending "%s"' % message)

    sock.sendall(message.encode())

    #Receive response from server
    response = sock.recv(4096)
    print("Result: ", response.decode())
finally:
    sock.close()
    
