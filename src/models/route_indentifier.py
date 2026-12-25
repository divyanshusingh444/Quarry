"""
Route identifier model
"""

from pydantic import BaseModel
from typing import Literal


class RouteIdentifier(BaseModel):
    """Model for routing queries to appropriate nodes"""
    route: Literal["index", "general", "search"]