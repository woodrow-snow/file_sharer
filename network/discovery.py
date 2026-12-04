import socket, time, json

UPD_PORT = 5001
TCP_PORT = 5000
USER_NAME = "Woodrow"

def broadcastInfo():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        # making socket able to broadcast
        s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

        # creating broadcast messasge
        jsonInfo = json.dumps({
            "type":"Discovery",
            "name":USER_NAME,
            "port":TCP_PORT
        })

        # broadcasting discover info
        while True:
            s.sendto(jsonInfo.encode(), ("255.255.255.255", UPD_PORT))
            print('Broadcasting discovery message...')
            time.sleep(3)