from fastapi import Depends
from app.services.notification_service import NotificationService

def get_notification_service() -> NotificationService:
    """Provider for NotificationService."""
    return NotificationService()
