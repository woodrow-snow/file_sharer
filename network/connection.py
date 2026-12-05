import socket, json

HOST_ALL = ''
PORT = 5000

'''
    This function is a socket that receives data from another device
    returns nothing
'''
def receiveData():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST_ALL,PORT))
        s.listen(1)
        conn, addr = s.accept()
        with conn:
            print('Connected by, ', addr)
            while True:
                data = conn.recv(1024)
                if not data: break
                else: 
                    data = json.loads(data.decode());
                    print(data)
                    # sending confirmation
                    conn.sendall(b"Received!")
                

'''
    This function is a socket that send data from device
    returns nothing
'''
def sendData(contact, MY_ID, MY_NAME, messages):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            messages.put(
                {
                    "status": "connecting"
                }
            )
            s.connect((contact.get('ip'),contact.get('port')))


            # creating send data
            testJson = json.dumps({
                "type": "ID",
                "senderID": MY_ID,
                "name": MY_NAME
            }) + "\n"

            messages.put(
                {
                    "status": "connected"
                }
            )

            s.sendall(testJson.encode())
            data = s.recv(1024)
            print('recieved', repr(data.decode()))
        except Exception as e:
            messages.put(
                {
                    "status": "error",
                    "error": f"{e}"
                }
            )