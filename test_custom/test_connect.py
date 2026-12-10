from network import connection
from network.contacts import getContacts

'''
    This function tests the connection sendData function
'''
def test_connectionSend():
    """Exercise the outgoing connection flow using discovered contact data.

    Select a contact and pass it to the network sender.
    """
    # getting contacts
    contacts = getContacts()

    print(list(contacts.values())[0])

    # sending data
    connection.sendData(list(contacts.values())[0])


'''
    This function tests the connection receiveData function
'''
def test_receiveData():
    """Exercise the incoming TCP connection listener.

    Run the listener and allow it to accept incoming connections.
    """
    connection.receiveData()