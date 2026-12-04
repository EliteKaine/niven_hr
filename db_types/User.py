import datetime
from typing import TypedDict, NotRequired

class User(TypedDict):
    """User type. All fields required except rank. The system treats an empty rank as Pledge-level."""
    name: str
    allegiance: str
    affiliations: list
    lastActivity: NotRequired[datetime.date]
    joinedAt: datetime.datetime
    rank: NotRequired[str] # rank may not always be specified. The system will treat unranked as Pledge-level.