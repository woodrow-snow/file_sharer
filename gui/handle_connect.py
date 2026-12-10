from . import setup
from network import connection
import threading

'''
    This function handles the connection between two computers.
'''
def handleConect(frm, cont, consts, messages, cid, disc_q,outgoing, incoming):
    """Start an outgoing connection and display its connection screen.

    Run the network operation in a background thread so the GUI remains responsive.
    """
    # creating thread for connection
    connect_thread = threading.Thread(
        target=connection.sendData,
        daemon=True,
        args=(cont,messages,cid,disc_q,outgoing, incoming)
    )

    connect_thread.start()

    '''
        This function handles the display and refresh of the current connecting status
    '''
    def handleConncetRefresh():
        """Refresh the connection screen and schedule its next refresh.

        This callback continues updating the view through Tkinter's event loop.
        """
        setup.displayConnect(frm,cont,consts,messages,disc_q,outgoing, incoming,cid,)

        frm.after(1000, setup.displayConnect, frm, cont, consts, messages,disc_q,outgoing, incoming,cid)

    handleConncetRefresh()