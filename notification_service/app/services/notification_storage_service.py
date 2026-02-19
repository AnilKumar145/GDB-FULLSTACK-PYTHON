"""
Notification Storage Service - Async File-based Storage

Handles persistent storage of notifications using async file I/O.
Uses aiofiles for non-blocking file operations.

Author: GDB Architecture Team
"""

import json
import os
import asyncio
import aiofiles
import aiofiles.os
from typing import List, Dict
from datetime import datetime
from app.config.settings import settings

DATA_FILE = settings.DATA_FILE


class NotificationStorage:
    """
    Async storage service for notifications.
    Uses aiofiles for non-blocking file I/O operations.
    """
    
    def __init__(self):
        # Ensure data directory exists synchronously at startup
        self._ensure_file_sync()

    def _ensure_file_sync(self):
        """Synchronous file check for initialization."""
        if not os.path.exists("data"):
            os.makedirs("data")
        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, "w") as f:
                json.dump([], f)

    async def _ensure_file(self):
        """Async file check and creation."""
        if not await aiofiles.os.path.exists("data"):
            os.makedirs("data")
        if not await aiofiles.os.path.exists(DATA_FILE):
            async with aiofiles.open(DATA_FILE, "w") as f:
                await f.write(json.dumps([]))

    async def _read_data(self) -> List[Dict]:
        """Async read data from file."""
        try:
            async with aiofiles.open(DATA_FILE, "r") as f:
                content = await f.read()
                return json.loads(content)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    async def _write_data(self, data: List[Dict]):
        """Async write data to file."""
        async with aiofiles.open(DATA_FILE, "w") as f:
            await f.write(json.dumps(data, indent=2))

    async def add_notification(self, recipient: str, message: str, type: str, mode: str = None):
        """Async add a new notification."""
        data = await self._read_data()
        new_note = {
            "id": len(data) + 1,
            "recipient": recipient,
            "message": message,
            "type": type,
            "mode": mode,
            "timestamp": datetime.now().isoformat(),
            "read": False
        }
        data.append(new_note)
        await self._write_data(data)

    async def get_notifications(self, recipient: str) -> List[Dict]:
        """Async get notifications for a specific recipient."""
        data = await self._read_data()
        # Filter by recipient (Account Number or Email)
        return [n for n in data if n["recipient"] == recipient]

    async def mark_all_as_read(self, recipient: str):
        """Async mark all notifications as read for a recipient."""
        data = await self._read_data()
        for n in data:
            if n["recipient"] == recipient:
                n["read"] = True
        await self._write_data(data)

    async def clear_notifications(self, recipient: str):
        """Async clear all notifications for a recipient."""
        data = await self._read_data()
        # Keep only notifications that DON'T belong to this recipient
        filtered_data = [n for n in data if n["recipient"] != recipient]
        await self._write_data(filtered_data)


storage = NotificationStorage()
