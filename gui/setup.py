import tkinter as tk
from network import contacts
from gui import display
import threading
import queue
from gui.text_thread import display_text

working_direct = {}

# these variables are used for the connection file to make listener go to connect page
main_frame = None
CONSTS = None

'''
    This function sets up and creats the main frame that all content will go into
'''
def setupMain(root, consts):
    """Create and configure the main application frame.

    Return the frame that contains the application's primary layout.
    """
    # creating main frame
    main = tk.Frame(root, bg=consts.get('main'))
    main.master.title('File Share')
    main.pack(fill=tk.BOTH, expand=True)

    # config main frame
    main.grid_columnconfigure(1, weight=1)
    main.grid_rowconfigure(0,weight=1)

    return main

'''
    This function sets up a content window to allow switching views
'''
def setupContent(main, consts):
    """Create the content frame inside the main application frame.

    Return the frame used to switch between application pages.
    """
    cont = tk.Frame(main, bg=consts.get('main'), padx=5, pady=5)
    cont.grid(row=0,column=1,sticky='nsew')

    return cont

'''
    This function creates a side menu inside of the main window of an app
'''
def createSideMenu(root, consts, main_frm,messages,cid,disc_q,outgoing, incoming):
    """Create the side menu and its page-navigation controls.

    The Home button switches the content area back to the home screen.
    """
    # frame for side menu
    frm = tk.Frame(root, width=200, bg=consts.get("menu"))
    # config for frm
    frm.grid(row=0,column=0,sticky='ns',)

    home_btn = tk.Button(
        frm,
        text="Home",
        bg=consts.get("ac1"),
        fg='black',
        cursor="hand2",
        font=consts.get('sideBtn'),
        relief='flat',
        command=lambda: show_page('home', main_frm,consts,messages,cid,disc_q,outgoing, incoming)
    )
    home_btn.grid(row=1,column=0, sticky='nsew', padx=3, pady=3)

'''
    This function handles the switching of pages from the side menu
'''
def show_page(page_code, cont_frm, consts,messages,cid,disc_q,outgoing, incoming):
    """Replace the current content with the requested page.

    Build the home screen when the page code is "home".
    """
    # removing all elements from current page
    for widget in cont_frm.winfo_children():
        widget.destroy()

    if page_code == "home":
        build_home(cont_frm,consts,messages,cid,disc_q,outgoing, incoming)

'''
    This function builds the home screen
'''
def build_home(frm,consts,messages,cid,disc_q,outgoing, incoming):
    """Build the home screen and start its background refresh callbacks.

    Show nearby devices and set up polling for connection handshake messages.
    """
    # setting globals in this file
    setVariables(main_frame,consts)

    # running message queue search
    frm.after(
        300,
        lambda: check_messsages(
            frm, CONSTS, messages, disc_q, outgoing, incoming, cid
        )
    )
    

    # ---------- frame for files -----------
    file_frm = tk.Frame(frm, bg=consts.get('menu'), width=400, height=500, padx=10, pady=10)
    file_frm.pack(fill=tk.BOTH, anchor='center')

    #  title for files frame 
    file_title = tk.Label(file_frm, text="Files to Share", font=consts.get('title'), bg=consts.get('menu'))
    file_title.pack(anchor='nw')

    #  Middle frame to display files 
    all_files = tk.Frame(file_frm, height=50, bg=consts.get('menu'))
    all_files.pack(fill=tk.X, pady=5,)

    #  add button for file frame 
    add_btn = tk.Button(
        file_frm,
        text="+ Add",
        bg=consts.get('ac1'),
        font=consts.get('sideBtn'),
        relief='flat',
        cursor='hand2'
    )
    add_btn.pack(anchor='se')

    # ---------- Nearby Devices ----------
    # header
    near_title = tk.Label(frm, font=consts.get('title'), text="Nearby Devices", bg=consts.get('main'))
    near_title.pack(pady=10, anchor='nw')

    found_queue = queue.Queue()

    contact_thread = threading.Thread(
        target=contacts.getContacts,
        daemon=True,
        args=(found_queue,)
    )
    contact_thread.start()

    # testing
    # print(found_queue)

    contacts_frm = tk.Frame(frm, bg=consts.get('main'))
    contacts_frm.pack(fill=tk.BOTH, expand=True)

    '''
        This function handles the refresh of the contacts section of the home page.
    '''
    def refreshContacts():
        """Refresh nearby-contact cards while the home frame exists.

        Schedule another refresh after updating the current contact list.
        """
        if not contacts_frm.winfo_exists():
            return

        display.displayContacts(
            found_queue,
            consts,
            contacts_frm,
            working_direct,
            frm,
            messages,
            cid,
            disc_q,
            outgoing,
            incoming,
        )

        frm.after(3000, refreshContacts)

    refreshContacts()

'''
    This function will show the computer you are connecting to and the status of that connection.
    Will include a file send option
'''
def displayConnect(main_frm, cont, consts, messsages, disc_q,outgoing,incoming, cid):
    """Build the connection screen for a selected contact.

    Display connection status, message history, message input, and disconnect control.
    """
    # destroying all children
    for widget in main_frm.winfo_children():
        widget.destroy()

    # ---------- creating connecting label ----------
    cont_label = tk.Label(
        main_frm,
        text=f"Connecting to: {cont.get("name")}",
        font=consts.get("title"),
        bg=consts.get("main"),
        )
    cont_label.pack(anchor="w")

    # getting top messages
    status = ""
    try:
        status = messsages.get_nowait()
    except queue.Empty as e:
        status = "No messages"

    if status.get("status") == "error":
        print(f"Recieved error: {status.get('error')}")

    # ---------- status label ----------
    status_lbl = tk.Label(
        main_frm,
        text=f"Status: {status.get("status")}",
        font=consts.get('sideBtn'),
        bg=consts.get('main')
    )
    status_lbl.pack(anchor="w")

    # ---------- Frame for sending and recieving message ----------
    message_frm = tk.Frame(main_frm, bg=consts.get('menu'))
    message_frm.pack()

    # frame to display messages
    display_frm = tk.Frame(message_frm, bg=consts.get('menu'))
    display_frm.pack(pady=5)

    history = []
    
    def refreshTexts():
        """Refresh the displayed conversation from the incoming-message queue.

        Schedule the next message-history refresh.
        """
        display_text(display_frm,incoming,history,consts)

        display_frm.after(500,refreshTexts)

    refreshTexts()

    # text frame
    text_frm = tk.Frame(message_frm,bg="white")
    text_frm.pack(pady=5)

    text_frm.rowconfigure(0, weight=1)
    text_frm.columnconfigure(0, weight=1) # text input
    text_frm.columnconfigure(1, weight=0) # send button

    # text input
    text_ui = tk.Entry(text_frm, font=consts.get('sideBtn'), justify='left', bg=consts.get('menu'))
    text_ui.grid(row=0, column=0)

    # send button
    send_btn = tk.Button(
        text_frm,
        font=consts.get('sideBtn'),
        bg=consts.get('ac1'),
        cursor='hand2',
        relief='flat',
        text='Send',
        command=lambda: handleSendMessage(text_ui.get().strip(),outgoing,cid,history,text_ui)
    )
    send_btn.grid(row=0, column=1)

    # ---------- disconnect button ----------
    disc_btn = tk.Button(
        main_frm,
        text='Disconnect',
        bg=consts.get('ac1'),
        cursor='hand2',
        font=consts.get('sideBtn'),
        relief='flat',
        command=lambda: disc_q.put({"type": "disconnect"})
    )
    disc_btn.pack(anchor='e')

def handleSendMessage(msg,outgoing,cid, history,entry):
    """Queue a non-empty outgoing message and clear the input field.

    Add the message to local history immediately for display.
    """
    print("[GUI] Send button pressed")

    if not msg:
        return

    messsage = {
            "type": "message",
            'msg': msg,
            'name': cid.get("name"),
            'id': cid.get("id"),
            'received': False,
    }

    # displaying locally
    history.append(messsage)

    # adding to outgoing
    outgoing.put(messsage)

    # clearing out text field
    entry.delete(0,"end")

'''
    sets to global variables to be called later
'''
def setVariables(frame,consts):
    """Store the main frame and constants for use by other GUI functions.

    Update the module-level references used by the connection listener.
    """
    global main_frame, CONSTS
    main_frame = frame
    CONSTS = consts

'''
    function to retrieve globals in another file
'''
def getVariables():
    """Return the stored main frame and GUI constants.

    The result is a two-item tuple containing those module-level references.
    """
    return (main_frame,CONSTS)

def check_messsages(content, consts, messages, disc_q, outgoing, incoming, cid):
    """Poll the shared message queue for a completed connection handshake.

    Open the connection screen when the handshake event arrives, otherwise poll again.
    """
    # testing
    
    try:
        while not messages.empty():
            # checking messasges
            m = messages.get_nowait()

            if m.get("status") == "handshake_complete":
                # testing
                print("Received handshake completed, displaying...")
                
                displayConnect(
                    content,
                    m.get("contact"),
                    consts,
                    messages,
                    disc_q,
                    outgoing, 
                    incoming,
                    cid
                )
                return
            if m.get("status") != 'handshake_complete':
                # testing
                print(f"returning message to queue: {m}")
                messages.put(m)
                return
            

    except queue.Empty:
        pass

    content.after(
        100,
        lambda: check_messsages(
            content,
            consts,
            messages,
            disc_q,
            outgoing, 
            incoming,
            cid
        )
    )