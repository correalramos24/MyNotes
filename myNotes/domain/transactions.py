from datetime import datetime as dt

from utils.controllers import AbstractPersistance, AbstractDomain
from utils.meta import MetaAbstractClass

from .definitions import *

from myNotes.persistance.database_controller import KeyObjectPersistance

class Domain(MetaAbstractClass):
    def __init__(self, root: Path):
        self._info("INITIALIZING MyNotes DOMAIN!")
        self.notes = DomainNotes(Path(root, "notes"))
        self.tasks = DomainTasks(Path(root, "tasks"))

class DomainNotes(AbstractDomain):
    def init_database(self, db_root) -> AbstractPersistance:
        return KeyObjectPersistance(db_root)

    def _create_new_instance(self):
        pass


class DomainTasks(AbstractDomain):
    def init_database(self, db_root) -> AbstractPersistance:
        return KeyObjectPersistance(db_root)

    def _create_new_instance(self):
        pass




