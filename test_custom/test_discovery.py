import socket, json


HOST = '0.0.0.0'
PORT = 5001

'''
    This function is meant to test the discover.py broadcastInfo function
    It prints out the received information and returns nothing
'''
def test_listenForBoardcast():
    """Listen for UDP discovery broadcasts and print their contact details.

    This test helper continues listening until the process is interrupted.
    """

    print('listening')

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        # allow address reusable
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # binding socket
        s.bind((HOST,PORT))

        while True:
            # getting broadcast
            data, addr = s.recvfrom(1024)

            # getting json and pulling attributes
            cleanData = json.loads(data.decode())
            
            senName = cleanData["name"]
            senPort = cleanData["port"]

            print(f'name:{senName}, port:{senPort}')

            

test_listenForBoardcast()