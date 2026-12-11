import cmd
from pathlib import Path
from myNotes.domain.note import Note
from utils.logger import MyLogger, LoggerLevels
from utils.controllers import MetaAbstractClass
from utils.x_domain import GenericDomain


class FrontendCLI(cmd.Cmd, MetaAbstractClass):
    intro = 'Welcome to the MyNotes CLI. Type help or ? to list commands.\n'
    prompt = '(MyNotes) '

    def __init__(self, root):
        MyLogger.set_verbose_level(LoggerLevels.DEBUG)
        self.root = root
        self.notes_dom = GenericDomain(Path(root, 'notes'), Note)
        super().__init__()

    def do_test_note(self, args):
        print("Adding note with fields", **args)
        self.notes_dom.create()

    def do_exit(self, args):
        """Finish the CLI"""
        print("Finishing myNotes CLI...")
        return True

    def do_disable_verbose(self, args):
        """Disable verbose"""
        self._disable_verbose()

    def do_enable_verbose(self, args):
        """Enable verbose"""
        self._enable_verbose()

