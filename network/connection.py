import socket, json
import threading
import uuid

HOST_ALL = ''
PORT = 5000

'''
    This function is a socket that receives data from another device
    returns nothing
'''
def receiveData(messages, cid, disc_q,outgoing, incoming):
    """Listen for incoming TCP connections.

    Start a worker thread to handle each accepted connection.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST_ALL,PORT))
        s.listen(1)
        
        while True:
            conn, addr = s.accept()

            threading.Thread(
                target=handle_connection,
                args=(messages,conn,addr,"recv",cid,disc_q, outgoing, incoming),
                daemon=True,
            ).start()
              
                

'''
    This function is a socket that send data from device
    returns nothing
'''
def sendData(contact, messages, cid,disc_q,outgoing, incoming):
    """Connect to a discovered contact and handle the TCP session.

    Report connection failures through the shared message queue.
    """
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
                outgoing, 
                incoming,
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
def handle_connection(messages, conn, addr, role, cid, disc_q, outgoing, incoming):  
    """Exchange messages over an established TCP connection.

    Perform the handshake, process queued traffic, and report closure.
    """
    buffer = ''
    
    try:
        print(f"[{role}] Connection established with {addr}")
        # handling handshake
        received_id = perform_handshake(conn,role,cid, messages)

        messages.put(
            {
                "status": "connected",
                "address": addr
            }
        )

        while True:
            #  checking if device we are on has disconncted
            if not disc_q.empty(): # and disc_q.get().get("type") == "disconnect"
                request = disc_q.get_nowait()

                if request.get("type") == "disconnect":
                    break

            conn.settimeout(0.1)

            # ---------- handling message stream ----------

            # checking for incoming messages
            try:
                message, buffer = receive_message(conn,buffer)
            except socket.timeout:
                message = None

            # processing incoming data if something was received
            if message is not None:
                # Detecing closed connection
                if message.get('type' == "disconnect"):
                    break

                if (
                    message.get('type') == "message"
                    and message.get('id') == received_id.get('id')
                ):
                    incoming.put({**message, "received": True})

           
            # sending message
            if not outgoing.empty():
                msg = outgoing.get_nowait()
                print("[NETWORK] Sending message:", msg)
                send_message(conn, msg)                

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

def perform_handshake(conn, role, cid, messsages):
    """Exchange and validate device IDs for a new connection.

    Return the remote device's ID information after the role-specific exchange.
    """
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
        # receiving sender id
        senderID, buffer = receive_message(conn,buffer)
        
        if not validate_id(senderID.get('id')):
            raise ValueError('Recieved an invalid computer ID')        
        
        # sending id back to sender
        send_message(conn, {
            'type':'ID',
            'id': cid.get("id"),
            'name': cid.get('name'),
        })
        
        # sending acknowledgement
        send_message(conn, {
            "type": "ACK",
        })

        # adding completed handshake message to open display message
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
        """Read one newline-delimited JSON message from a socket.

        Return the decoded message and any unconsumed data in the buffer.
        """
        while "\n" not in buffer:
            try:
                data = conn.recv(1024)
            except socket.timeout:
                return None, buffer

            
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
    """Serialize and send one newline-delimited JSON message.

    Use the framing expected by receive_message.
    """
    data = json.dumps(message) + "\n"
    conn.sendall(data.encode())

'''
    Validates a received ID
'''
def validate_id(id):
    """Check whether a value can be parsed as a UUID.

    Return True for a valid UUID and False for invalid or unsupported values.
    """
    try:
        uuid.UUID(id)
        return True
    except (ValueError, TypeError, AttributeError):
        return False