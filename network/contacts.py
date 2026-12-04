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
            print('in try')
            while True:
                # getting broadcast
                print('trying to get data')
                data, addr = s.recvfrom(1024)

                print('data received!')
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

        except KeyboardInterrupt:
            print('\nStopping search...')

    return contacts


contacts = getContacts()
print(contacts)