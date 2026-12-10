from . import setup
from network import connection
import threading

'''
    This function handles the connection between two computers.
'''
def handleConect(frm, cont, consts, messages, cid, disc_q,m_steam):
    # creating thread for connection
    connect_thread = threading.Thread(
        target=connection.sendData,
        daemon=True,
        args=(cont,messages,cid,disc_q,m_steam)
    )

    connect_thread.start()

    '''
        This function handles the display and refresh of the current connecting status
    '''
    def handleConncetRefresh():
        setup.displayConnect(frm,cont,consts,messages,disc_q,m_steam,cid,)

        frm.after(1000, setup.displayConnect, frm, cont, consts, messages, cid, disc_q,m_steam)

    handleConncetRefresh()