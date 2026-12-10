import tkinter as tk
from gui import setup

'''
    This function is GUI that will run along side the networking back end code.
'''

# constants in dict
CONSTS = {
    # colors
    "main": "#382F2E",
    "menu": "#655453",
    "ac1":"#AABF9B",
    "ac2": "#C2FFDE",

    # fonts
    "sideBtn": ('Helvetica', 14),
    "title": ('Helvetica', 18),
}

def getConsts():
    return CONSTS

def app(messages,cid,disc_q, m_steam):
    # creating root
    root = tk.Tk()
    root.geometry('500x400')

    # creating main
    main = setup.setupMain(root, CONSTS)

    # creating content screen
    content = setup.setupContent(main, CONSTS)

    # setting up side menu
    setup.createSideMenu(main, CONSTS, content,messages,cid,disc_q,m_steam)

    # Building home screen for start view:
    setup.build_home(content,CONSTS, messages,cid,disc_q,m_steam)

    # running message queue search
    root.after(
        300,
        lambda: setup.check_messsages(
            root,content, CONSTS, messages, disc_q, m_steam, cid
        )
    )

    # running main loop
    root.mainloop()