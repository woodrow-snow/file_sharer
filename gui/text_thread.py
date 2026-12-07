import uuid
import tkinter as tk

all_texts = {}

def display_text(frm,text_msg,cid,consts):
    # adding text to all_texts
    all_texts[uuid.uuid4()] = {
        "from": cid,
        "text": text_msg
    }

    # ---------- displaying text ----------
    # frame
    msg_frm = tk.Frame(frm,bg=consts.get('menu'))
    msg_frm.pack(padx=3,pady=3)

    msg_frm.rowconfigure(0,weight=1)
    msg_frm.columnconfigure(0,weight=0)
    msg_frm.columnconfigure(0,weight=1)

    # sender name
    sender_lbl = tk.Label(msg_frm,text=cid.get('name'),font=consts.get('sideBtn'))
    sender_lbl.grid(row=0,column=0)

    # sender message
    message_lbl = tk.Label(msg_frm,text=text_msg,font=consts.get('sideBtn'))
    message_lbl.grid(row=0,column=1)