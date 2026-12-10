import socket, json
import threading
import uuid
from gui.setup import getVariables
from gui.setup import displayConnect

HOST_ALL = ''
PORT = 5000

'''
    This function is a socket that receives data from another device
    returns nothing
'''
def receiveData(messages, cid, disc_q, m_steam,consts):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST_ALL,PORT))
        s.listen(1)
        
        while True:
            conn, addr = s.accept()

            threading.Thread(
                target=handle_connection,
                args=(messages,conn,addr,"recv",cid,disc_q, m_steam),
                daemon=True,
            ).start()
              
                

'''
    This function is a socket that send data from device
    returns nothing
'''
def sendData(contact, messages, cid,disc_q,m_steam):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            messages.put(
                {
                    "status": "connecting"
                }
            )

            # connecting with receiver
            s.connect((contact.get('ip'),contact.get('port')))

            handle_connection(
                messages,
                s,
                contact,
                "send",
                cid,
                disc_q,
                m_steam,
            )

        except Exception as e:
            messages.put(
                {
                    "status": "error",
                    "error": f"{e}"
                }
            )

'''
    Handles established TCP connections
'''
def handle_connection(messages, conn, addr, role, cid, disc_q, m_steam):  
    try:
        print(f"[{role}] Connection established with {addr}")
        # handling handshake
        received_id = perform_handshake(conn,role,cid, messages,disc_q,m_steam)

        messages.put(
            {
                "status": "connected",
                "address": addr
            }
        )

        while True:
            #  checking if device we are on has disconncted
            if not disc_q.empty() and disc_q.get().get("type") == "disconnect":
                break

            buffer = ''

            message, buffer = receive_message(conn,buffer)

            # Detecing closed connection
            if not message:
                break

            # handling disconnect from other user
            if message.get("type") == 'disconnect':
                break

            # ---------- handling message stream ----------
            # sending message
            if not m_steam.empty():
                msg = m_steam.get()
                msg["name"] = cid.get('name')
                msg["id"] = cid.get('id')

                send_message(conn, msg)

            # receiving message
            if message.get('type') == "message" and message.get('id') == received_id:
                # create a new entry in the message chat create dict for messages
                m_steam.put({**message, "received":True})
                

    except Exception as e:
        print(f"[{role}] Connection error: {e}")
        messages.put(
            {
                "status": "error",
                "error": f"{e}"
            }
        )
    finally:
        print(f"[{role}] Closing connection with {addr}")
        conn.close()

        messages.put({
            "status": "disconnected",
            "address": addr
        })

def perform_handshake(conn, role, cid, messsages,disc_q,m_stream):
    buffer = ''

    # ---------- if sender ----------
    if role == "send":
        # send receiver id
        send_message(conn, {
            'type':'ID',
            'id': cid.get("id"),
            'name': cid.get('name'),
        })

        # getting id from receiver
        receiverID, buffer = receive_message(conn, buffer)
        print(f'Received: {receiverID}')

        # validating ID
        if not validate_id(receiverID.get('id')):
            raise ValueError('Recieved an invalid computer ID')
            
        # sending acknowledgement
        send_message(conn, {
            "type": "ACK",
        })

        return receiverID
        

    # ---------- if receiver ----------
    if role == "recv":
        print("[recv] Connection handler started")
        # receiving sender id
        senderID, buffer = receive_message(conn,buffer)
        print(f"[recv] Received: {senderID}")
        
        if not validate_id(senderID.get('id')):
            raise ValueError('Recieved an invalid computer ID')

        # moving recv to connection page so they can terminate if desired.
        
        
        print("[recv] Sending ID")

        # sending id back to sender
        send_message(conn, {
            'type':'ID',
            'id': cid.get("id"),
            'name': cid.get('name'),
        })

        print("[recv] ID sent")
        
        # sending acknowledgement
        send_message(conn, {
            "type": "ACK",
        })

        # print("[recv] getting variables")
        # frm, consts = getVariables()
        # try:
        #     print('[recv] displaying connection screen')
        #     displayConnect(frm,{"name":senderID.get("name")},consts,messsages,disc_q,m_stream, cid)
        # except Exception as e:
        #     print(f"Exepction in displaying connection screen: {e}")

        # adding completed handshake message
        messsages.put({
            "status": "handshake_complete",
            "contact": {
                "name": senderID.get("name")
            }
        })

        return senderID

'''
    receives messages and makes sure each one is split up and returend
'''
def receive_message(conn, buffer):
    while "\n" not in buffer:
        data = conn.recv(1024)

        if not data:
            raise ConnectionError('Connection closed')

        buffer += data.decode()

        # seperating the first message from the remaining data
        message, buffer = buffer.split("\n", 1)

        return json.loads(message), buffer

'''
    This function ensures that data is sent the same way each time for receive_messages
'''
def send_message(conn, message):
    data = json.dumps(message) + "\n"
    conn.sendall(data.encode())

'''
    Validates a received ID
'''
def validate_id(id):
    try:
        uuid.UUID(id)
        return True
    except (ValueError, TypeError, AttributeError):
        return False