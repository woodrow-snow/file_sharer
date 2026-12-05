from network.connection import receiveData
from network.discovery import broadcastInfo
from gui import app
import threading

# starting broadcast and moving to background thread
broadcast_thread = threading.Thread(
    target=broadcastInfo,
    daemon=True
).start()

# starting receive data to be prepared for transmission
tcp_connect_thread = threading.Thread(
    daemon=True,
    target=receiveData
).start()

# Running GUI
app.app()