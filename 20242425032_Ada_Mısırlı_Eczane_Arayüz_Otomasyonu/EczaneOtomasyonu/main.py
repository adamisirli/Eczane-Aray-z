from tkinter import *

from login_chooser import LoginChooser


def start_app():

    global root

    try:
        if 'root' in globals() and root.winfo_exists():
            root.destroy()
    except Exception:
        pass

    root = Tk()

    LoginChooser(root)
    root.mainloop()


if __name__ == "__main__":
    start_app()