from typing import TypedDict
from typing import NotRequired

class System(TypedDict):
    _id: str
    controller: NotRequired[str]
    architect: NotRequired[str]