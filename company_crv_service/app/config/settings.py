"""
Company CRV Service - Configuration Settings

Environment-based configuration using pydantic-settings.

Author: GDB Architecture Team
"""

from typing import Optional
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Company CRV Service Configuration
    """
    # Environment
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    
    # Service Configuration
    SERVICE_NAME: str = "GDB-Company-CRV-Service"
    TITLE: str = "GDB Company CRV Service"
    DESCRIPTION: str = "Third-party Simulation API for validating Company Registration Numbers"
    PORT: int = 8006
    HOST: str = "0.0.0.0"
    
    # Inter-Service URLs (StandardizedPlural and LegacySingular)
    ACCOUNTS_SERVICE_URL: str = "http://localhost:8001"
    ACCOUNT_SERVICE_URL: str = "http://localhost:8001"
    
    TRANSACTIONS_SERVICE_URL: str = "http://localhost:8002"
    TRANSACTION_SERVICE_URL: str = "http://localhost:8002"
    
    USERS_SERVICE_URL: str = "http://localhost:8003"
    USER_SERVICE_URL: str = "http://localhost:8003"
    
    AUTH_SERVICE_URL: str = "http://localhost:8004"
    AADHAR_SERVICE_URL: str = "http://localhost:8005"
    COMPANY_SERVICE_URL: str = "http://localhost:8006"
    NOTIFICATION_SERVICE_URL: str = "http://localhost:8007"
    PAYMENT_GATEWAY_SERVICE_URL: str = "http://localhost:8008"

    # API Configuration
    API_V1_PREFIX: str = "/api/v1"
    
    # CORS
    CORS_ALLOWED_ORIGINS: list = ["*"]
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding='utf-8',
        case_sensitive=False,
        extra='ignore'
    )


# Global settings instance
settings = Settings()
