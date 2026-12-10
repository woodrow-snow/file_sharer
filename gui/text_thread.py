import uuid
import tkinter as tk
import queue

all_texts = {}

def display_text(frm, m_stream, cid,consts):
    print('[GUI] Updating Chat display')

    # gettin queue size
    q_size = m_stream.qsize()

    # adding text to all_texts
    for _ in range(q_size):
        try:
            currMsg = m_stream.get_nowait()
        except queue.Empty:
            break

        if currMsg.get('type') == "message":
            all_texts[str(uuid.uuid4())] = {**currMsg}

            if currMsg.get('received') == False:
                m_stream.put(currMsg)

    # destroying all previous children
    for w in frm.winfo_children():
        w.destroy()

    # creating line for each message
    for t in all_texts.values(): 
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
   