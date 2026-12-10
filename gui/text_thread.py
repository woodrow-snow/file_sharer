import uuid
import tkinter as tk
import queue


def display_text(frm, incoming, history,consts):
    print('[GUI] Updating Chat display')

    # adding text to all_texts
    while True:
        try:
            message = incoming.get_nowait()
            history.append(message)
        except queue.Empty:
            break;
    

    # destroying all previous children
    for w in frm.winfo_children():
        w.destroy()

    # creating line for each message
    for t in history: 
        # ---------- displaying text ----------
        # frame
        msg_frm = tk.Frame(frm,bg=consts.get('menu'))
        msg_frm.pack(padx=3,pady=3)

        msg_frm.rowconfigure(0,weight=1)
        msg_frm.columnconfigure(0,weight=0)
        msg_frm.columnconfigure(0,weight=1)

        # sender name
        sender_lbl = tk.Label(msg_frm,text=t.get('name'),font=consts.get('sideBtn'))
        sender_lbl.grid(row=0,column=0)

        # sender message
        message_lbl = tk.Label(msg_frm,text=t.get('msg'),font=consts.get('sideBtn'))
        message_lbl.grid(row=0,column=1)
   