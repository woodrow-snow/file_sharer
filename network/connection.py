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


'''
    This function is a socket that send data from device
    returns nothing
'''
def sendData(contact):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((contact.get('ip'),PORT))

        # creating send data
        testJson = json.dumps({
            "senderID": (contact.get('ip'),contact.get('port')),
            "name": contact.get('name')
        })

        s.sendall(testJson.encode())
        data = s.recv(1024)
        print('recieved', repr(data.decode()))