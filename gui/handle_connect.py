from . import setup
from network import connection
import threading
import queue

'''
    This function handles the connection between two computers.
'''
def handleConect(frm, cont, consts):
    # creating queue for status messages
    messages = queue.Queue()
    
    # creating thread for connection
    connect_thread = threading.Thread(
        target=connection.sendData,
        daemon=True,
        args=(cont,"id","Wood",messages)
    )

    connect_thread.start()

    '''
        This function handles the display and refresh of the current connecting status
    '''
    def handleConncetRefresh():
        setup.displayConnect(frm,cont,consts,messages)

        frm.after(3000, setup.displayConnect, frm, cont, consts, messages)

    handleConncetRefresh()
