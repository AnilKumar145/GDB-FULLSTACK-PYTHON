from pydantic.dataclasses import dataclass
from enum import Enum
from typing import Optional

class NotificationType(str, Enum):
    INFO = "INFO"
    SUCCESS = "SUCCESS" 
    WARNING = "WARNING"
    ERROR = "ERROR"

@dataclass
class NotificationRequest:
    recipient: str
    message: str
    type: NotificationType = NotificationType.INFO
    title: Optional[str] = None
    mode: Optional[str] = None
