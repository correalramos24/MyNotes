#!/bin/python3
from utils.logger import MyLogger
from myNotes.frontend.NotesShell import *
import sys

def main_cli():
    MyLogger.info("Init cli mode...")
    frontend = FrontendCLI("/home/vcorreal/myNotes")
    frontend.cmdloop()


if __name__ == "__main__":
    if len(sys.argv) == 1:
        main_cli()
    else:
        raise Exception("Not implemented yet")
