

import datetime as dt
from typing import List
from dataclasses import dataclass, field

from utils.meta import MetaAbstractClass
from utils.x_domain import GenericObject

@dataclass
class Note(MetaAbstractClass, GenericObject):
    title: str
    content: str = None
    tags: List[str] = None
    created : dt.datetime = field(default_factory=dt.datetime.now)

    def get_id(self):
        return self.title.encode("utf-8")

