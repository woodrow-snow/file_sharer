from network import connection
from network.contacts import getContacts

'''
    This function tests the connection sendData function
'''
def test_connectionSend():
    # getting contacts
    contacts = getContacts()

    print(list(contacts.values())[0])

    # sending data
    connection.sendData(list(contacts.values())[0])


'''
    This function tests the connection receiveData function
'''
def test_receiveData():
    connection.receiveData()