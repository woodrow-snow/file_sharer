import socket,json 

HOST = '0.0.0.0'
PORT = 5001

'''
    This function listens for discovery broadcasts
    returns dict
'''
def getContacts():
    contacts = {}

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        # allow address reusable
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # binding socket
        s.bind((HOST,PORT))

        print('Listening for contacts...')

        try:
            while True:
                # getting broadcast
                data, addr = s.recvfrom(1024)

                # getting json and pulling attributes
                cleanData = json.loads(data.decode())

                if cleanData.get("type") == "Discovery":
                    senName = cleanData["name"]
                    senPort = cleanData["port"]

                    contactID = (addr[0], senPort)

                    if contactID not in contacts:
                        contacts[contactID] = {
                            "name": senName,
                            "ip": addr[0],
                            "port":senPort
                        }

                        print(f'Found contact: {senName} ({addr[0]})')

                        # might be able to send code back to tell other computer to spot and continue program

        except KeyboardInterrupt:
            print('\nStopping search...')

    return contacts
