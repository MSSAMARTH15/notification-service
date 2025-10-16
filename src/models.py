# src/models.py

from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class NotificationRequest(BaseModel):
    channel: str
    recipients: List[str]
    message: Optional[str] = None     # Can be None
    templateId: Optional[str] = None # Can be None
    data: Dict[str, str] = Field(default_factory=dict) # Defaults to an empty {}