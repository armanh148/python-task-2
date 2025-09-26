# main.py - CLI logic for Personal Finance Tracker

from helpers import *
from gui import root, setup_gui

def main():
    """
    Main function to launch GUI.
    """
    setup_gui()
    root.mainloop()

if __name__ == "__main__":
    main()
