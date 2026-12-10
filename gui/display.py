import tkinter as tk
import time
from . import handle_connect

'''
    this function is used to loop through all found contacts and display them identically
    returns all contacts displayed in one frame
'''
def displayContacts(queue, consts, contacts_frm, working_direct, content_frm, messages,cid, disc_q,outgoing, incoming):
    """Refresh the contact cards from the discovery queue.

    Update the known-contact mapping, remove stale entries, and render its cards.
    """
    # testing
    # print(working_direct)
    
    # ---------- Destroying old widgets ----------
    for w in contacts_frm.winfo_children():
        w.destroy()
    
    # ---------- Taking queue items and comparing to current values ----------
    # this dict will hold all discovered computers, queue is just giving data
    # if the working directory is not empty check contacts
    try:
        while not queue.empty():
            cur_item = queue.get_nowait()        
            cur_id = (cur_item["ip"],cur_item["port"])

            if cur_id in working_direct:
                # if the current item and the current contact are the same, updating last seen
                working_direct[cur_id].update(cur_item)
            else:
                # if the cur_item is not found in the working directory, then it needs to be added.
                working_direct[cur_id] = cur_item
    except Exception as e:
        print(f'issue occurred: {e}')

    # go though working direct to ensure that all last_seens are within 3 minutes, if they aren't, remove them.
    for cont_id, cont in list(working_direct.items()):
        if time.monotonic() - cont["last_seen"] >= 180:
            print(f'Removing: {cont["name"]}...')
            del working_direct[cont_id]

    # ----------- creating cards based on current directory -----------
    for cont_id, cont in working_direct.items():

        # creating frame for contact
        cont_frm = tk.Frame(contacts_frm, bg=consts.get('menu'),padx=3,pady=3)
        cont_frm.pack(fill=tk.BOTH, pady=2)

        # config frame for grid
        cont_frm.rowconfigure(0, weight=1)
        cont_frm.columnconfigure(2, weight=1)

        # creating frame as temp image
        desktop_icon = tk.Frame(cont_frm, bg='blue', padx=3, pady=3, width=30, height=30)
        desktop_icon.grid(row=0,column=0)

        # contact name
        cont_name = tk.Label(
            cont_frm,
            text=cont.get("name"),
            font=consts.get('sideBtn'),
            bg=consts.get('menu')
        )
        cont_name.grid(row=0,column=1)

        # Connect Button
        con_btn = tk.Button(
            cont_frm,
            text='Connect',
            font=consts.get('sideBtn'),
            bg=consts.get('ac1'),
            relief='flat',
            cursor='hand2',
            command=lambda c=cont: handle_connect.handleConect(content_frm,c,consts,messages,cid,disc_q,outgoing, incoming)
        )
        con_btn.grid(row=0, column=2, sticky='e')