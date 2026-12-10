import socket, time, json

UPD_PORT = 5001
TCP_PORT = 5000

'''
    Sends out discovery information using UDP method
'''
def broadcastInfo(name):
    """Broadcast this device's discovery information over UDP.

    Repeat the announcement periodically so nearby clients can find the device.
    """
    print('Broadcasting discovery message...')
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        # making socket able to broadcast
        s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

        # creating broadcast messasge
        jsonInfo = json.dumps({
            "type":"Discovery",
            "name":name,
            "port":TCP_PORT
        })

        # broadcasting discover info
        while True:
            s.sendto(jsonInfo.encode(), ("255.255.255.255", UPD_PORT))
            time.sleep(3)