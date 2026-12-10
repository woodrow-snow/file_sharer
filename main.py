from network.connection import receiveData
from network.discovery import broadcastInfo
from gui import app
import threading
import queue
import uuid
import tkinter as tk

# creating message queue and disconnect queue
# internal message queue
messages = queue.Queue()

# disconnection queue
disc_q = queue.Queue()

# for outgoing messages
outgoing = queue.Queue()

# for incoming messages
incoming = queue.Queue()

# creating ID for each device
ID = {
    "name": "Wood's Computer",
    "id": str(uuid.uuid4())
}

# testing
print(f"ID for this session: {ID.get('id')}")

broad_name = ID.get('name')

# starting broadcast and moving to background thread
broadcast_thread = threading.Thread(
    target=broadcastInfo,
    daemon=True,
    args=(broad_name,)
).start()

# creating text message display frame to use across listener and sender
consts = app.getConsts()

# starting receive data to be prepared for transmission
tcp_connect_thread = threading.Thread(
    daemon=True,
    target=receiveData,
    args=(messages,ID, disc_q,outgoing, incoming)
).start()

# Running GUI
app.app(messages, ID, disc_q, outgoing, incoming)