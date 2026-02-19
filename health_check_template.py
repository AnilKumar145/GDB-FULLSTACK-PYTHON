# Health Check Endpoint Template
# Add this to each service's main route file

from datetime import datetime
from fastapi import APIRouter

@router.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint for deployment monitoring."""
    return {
        "status": "healthy",
        "service": "service-name",  # Replace with actual service name
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }