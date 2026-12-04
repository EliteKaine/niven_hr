from datetime import datetime as timestamp
from typing import TypedDict
from typing import NotRequired

class Contribution(TypedDict):
    userName: str
    systemName: str
    merits: int
    method: str
    contributedAt: timestamp
    source: NotRequired[str]