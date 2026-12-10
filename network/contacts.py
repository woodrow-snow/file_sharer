import socket,json 
import queue
import time

HOST = '0.0.0.0'
PORT = 5001

'''
    This function listens for discovery broadcasts
    returns dict
'''
def getContacts(found_queue):
    """Listen for UDP discovery announcements and enqueue discovered contacts.

    Each queue item includes the sender's name, address, port, and last-seen time.
    """
    # contacts = {}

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
                    
                    found_queue.put({
                        "name": senName,
                        "ip": addr[0],
                        "port": senPort,
                        "last_seen": time.monotonic()
                    })

                    # print(f'Found contact: {senName} ({addr[0]})')

                    # might be able to send code back to tell other computer to spot and continue program

        except KeyboardInterrupt:
            print('\nStopping search...')