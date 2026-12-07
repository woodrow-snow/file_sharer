from network.connection import receiveData
from network.discovery import broadcastInfo
from gui import app
import threading
import queue
import uuid
import tkinter as tk

# creating message queue and disconnect queue
messages = queue.Queue()
disc_q = queue.Queue()
m_steam = queue.Queue()

# creating ID for each device
ID = {
    "name": "Wood's Computer",
    "id": uuid.uuid4()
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
display_frm = tk.Frame(bg=consts.get('menu'))

# starting receive data to be prepared for transmission
tcp_connect_thread = threading.Thread(
    daemon=True,
    target=receiveData,
    args=(messages,ID, disc_q, m_steam,consts,display_frm)
).start()

# Running GUI
app.app(messages, ID, disc_q, m_steam, display_frm)