# Overview

This program uses UDP to broadcast connection information to computers on your network. It also uses a TCP connection when you connect to a second computer. All you need is two different computers. Run the main.py file and everything should be ready to go!

I wanted to learn how to transfer files between devices and this is the first step in that process. This program transfers json messages between computers on the same network

[Software Demo Video]https://youtu.be/Bqy0MmDp6pQ

# Network Communication

This program uses a peer-to-peer connection to transfer json messages

I am using both TCP and UDP. The UPD uses port 5001 and the TCP uses port 5000. They are hard coded into the software and can be changed in main.py. The program handles connection by getting the ip address and port from the UDP message.

The format of messages being sent is JSON converted to something readable when displayed to the user.

# Development Environment

I used VSCode for the development ChatGPT to provide me some guidence on how to get started and for debugging.

This program uses python. The libraries I used include socket, queue, threading, uuid, tkinter, time and json.

# Useful Websites

{Make a list of websites that you found helpful in this project}
* [Python Documentation]https://docs.python.org/3/library/socket.html#example
* [W3 Schools]https://www.w3schools.com/python/ref_module_socket.asp
* [GeeksforGeeks]https://www.geeksforgeeks.org/python/python-tkinter-frame-widget/


# Future Work

* Added settings page that allows a user to edit their name and port
* Update the program to send files instead of json
* When you select the home page from the connection screen, the current TCP connection needs to be terminated.