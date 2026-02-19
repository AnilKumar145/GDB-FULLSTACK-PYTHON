#!/usr/bin/env python3
"""
Create production environment files for all services.
These will be used as templates for Render deployment.
"""

import os
from pathlib import Path

# Environment templates for each service
ENV_TEMPLATES = {
    "auth_service": """# Auth Service - Production Environment
ENVIRONMENT=production
DEBUG=False
PORT=8004
LOG_LEVEL=INFO

# Database (will be replaced by Render)
DATABASE_URL=postgresql://user:password@host:5432/database?options=-csearch_path%3Dauth_service

# JWT Configuration
JWT_SECRET_KEY=your-production-jwt-secret-key
JWT_ALGORITHM=HS256

# CORS
CORS_ALLOWED_ORIGINS=*
""",

    "users_service": """# Users Service - Production Environment
ENVIRONMENT=production
DEBUG=False
PORT=8003
LOG_LEVEL=INFO

# Database (will be replaced by Render)
DATABASE_URL=postgresql://user:password@host:5432/database?options=-csearch_path%3Dusers_service

# JWT Configuration (must match auth service)
JWT_SECRET_KEY=your-production-jwt-secret-key
JWT_ALGORITHM=HS256

# Service URLs (will be replaced by Render)
AUTH_SERVICE_URL=https://gdb-auth-service.onrender.com

# CORS
CORS_ALLOWED_ORIGINS=*
""",

    "accounts_service": """# Accounts Service - Production Environment
ENVIRONMENT=production
DEBUG=False
PORT=8001
LOG_LEVEL=INFO

# Database (will be replaced by Render)
DATABASE_URL=postgresql://user:password@host:5432/database?options=-csearch_path%3Daccounts_service

# Security
JWT_SECRET_KEY=your-production-jwt-secret-key
JWT_ALGORITHM=HS256
PIN_ENCRYPTION_KEY=your-production-pin-encryption-key

# Service URLs (will be replaced by Render)
AUTH_SERVICE_URL=https://gdb-auth-service.onrender.com
USERS_SERVICE_URL=https://gdb-users-service.onrender.com
AADHAR_SERVICE_URL=https://gdb-aadhar-service.onrender.com
COMPANY_SERVICE_URL=https://gdb-company-crv-service.onrender.com
NOTIFICATION_SERVICE_URL=https://gdb-notification-service.onrender.com

# CORS
CORS_ALLOWED_ORIGINS=*
""",

    "transactions_service": """# Transactions Service - Production Environment
ENVIRONMENT=production
DEBUG=False
PORT=8002
LOG_LEVEL=INFO

# Database (will be replaced by Render)
DATABASE_URL=postgresql://user:password@host:5432/database?options=-csearch_path%3Dtransactions_service

# JWT Configuration
JWT_SECRET_KEY=your-production-jwt-secret-key
JWT_ALGORITHM=HS256

# Service URLs (will be replaced by Render)
AUTH_SERVICE_URL=https://gdb-auth-service.onrender.com
ACCOUNTS_SERVICE_URL=https://gdb-accounts-service.onrender.com
PAYMENT_GATEWAY_SERVICE_URL=https://gdb-payment-gateway-service.onrender.com
NOTIFICATION_SERVICE_URL=https://gdb-notification-service.onrender.com

# CORS
CORS_ALLOWED_ORIGINS=*
""",

    "aadhar_service": """# Aadhar Service - Production Environment
ENVIRONMENT=production
DEBUG=False
PORT=8005
LOG_LEVEL=INFO

# Database (will be replaced by Render)
DATABASE_URL=postgresql://user:password@host:5432/database?options=-csearch_path%3Daadhar_service

# JWT Configuration
JWT_SECRET_KEY=your-production-jwt-secret-key
JWT_ALGORITHM=HS256

# CORS
CORS_ALLOWED_ORIGINS=*
""",

    "company_crv_service": """# Company CRV Service - Production Environment
ENVIRONMENT=production
DEBUG=False
PORT=8006
LOG_LEVEL=INFO

# Database (will be replaced by Render)
DATABASE_URL=postgresql://user:password@host:5432/database?options=-csearch_path%3Dcompany_crv_service

# JWT Configuration
JWT_SECRET_KEY=your-production-jwt-secret-key
JWT_ALGORITHM=HS256

# CORS
CORS_ALLOWED_ORIGINS=*
""",

    "notification_service": """# Notification Service - Production Environment
ENVIRONMENT=production
DEBUG=False
PORT=8007
LOG_LEVEL=INFO

# Database (will be replaced by Render)
DATABASE_URL=postgresql://user:password@host:5432/database?options=-csearch_path%3Dnotification_service

# JWT Configuration
JWT_SECRET_KEY=your-production-jwt-secret-key
JWT_ALGORITHM=HS256

# Email Configuration (optional)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# CORS
CORS_ALLOWED_ORIGINS=*
""",

    "central_payment_gateway_service": """# Payment Gateway Service - Production Environment
ENVIRONMENT=production
DEBUG=False
PORT=8008
LOG_LEVEL=INFO

# Database (will be replaced by Render)
DATABASE_URL=postgresql://user:password@host:5432/database?options=-csearch_path%3Dpayment_gateway_service

# JWT Configuration
JWT_SECRET_KEY=your-production-jwt-secret-key
JWT_ALGORITHM=HS256

# Payment Gateway Configuration
GATEWAY_API_KEY=your-payment-gateway-api-key
GATEWAY_SECRET_KEY=your-payment-gateway-secret-key

# CORS
CORS_ALLOWED_ORIGINS=*
""",

    "frontend": """# Frontend - Production Environment
VITE_APP_NAME=GDB Banking
VITE_APP_VERSION=1.0.0

# Backend Service URLs (will be replaced by Render)
VITE_ACCOUNTS_SERVICE_URL=https://gdb-accounts-service.onrender.com
VITE_TRANSACTIONS_SERVICE_URL=https://gdb-transactions-service.onrender.com
VITE_USERS_SERVICE_URL=https://gdb-users-service.onrender.com
VITE_AUTH_SERVICE_URL=https://gdb-auth-service.onrender.com
VITE_AADHAR_SERVICE_URL=https://gdb-aadhar-service.onrender.com
VITE_COMPANY_CRV_SERVICE_URL=https://gdb-company-crv-service.onrender.com
VITE_NOTIFICATION_SERVICE_URL=https://gdb-notification-service.onrender.com
VITE_PAYMENT_GATEWAY_URL=https://gdb-payment-gateway-service.onrender.com
"""
}

def create_env_file(service_name, env_content):
    """Create .env.production file for a service."""
    service_path = Path(service_name)
    
    if not service_path.exists():
        print(f"⚠️  Service directory not found: {service_name}")
        return False
    
    env_file = service_path / ".env.production"
    
    with open(env_file, 'w') as f:
        f.write(env_content)
    
    print(f"✅ Created {env_file}")
    return True

def main():
    """Create production environment files for all services."""
    print("📝 Creating production environment files...")
    
    success_count = 0
    for service_name, env_content in ENV_TEMPLATES.items():
        if create_env_file(service_name, env_content):
            success_count += 1
    
    print(f"\n✅ Created {success_count}/{len(ENV_TEMPLATES)} environment files")
    print("\n📋 Next steps:")
    print("1. Review and customize the environment files")
    print("2. Update any service-specific configurations")
    print("3. Ensure all secrets are properly configured")

if __name__ == "__main__":
    main()