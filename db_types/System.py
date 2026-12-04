from typing import TypedDict
from typing import NotRequired

class System(TypedDict):
    systemName: str
    controller: NotRequired[str]
    architect: NotRequired[str]