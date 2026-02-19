#!/usr/bin/env python3
"""
Script to update database connections for schema-based deployment.
This updates all services to use the correct schema in their database connections.
"""

import os
from pathlib import Path

# Schema mappings for each service
SCHEMA_MAPPINGS = {
    "auth_service": "auth_service",
    "users_service": "users_service", 
    "accounts_service": "accounts_service",
    "transactions_service": "transactions_service",
    "aadhar_service": "aadhar_service",
    "company_crv_service": "company_crv_service",
    "notification_service": "notification_service",
    "central_payment_gateway_service": "payment_gateway_service"
}

def update_database_config(service_name, schema_name):
    """Update database configuration for a service to use the correct schema."""
    
    # Common database configuration files to check
    config_files = [
        f"{service_name}/app/database/db.py",
        f"{service_name}/app/database/connection.py",
        f"{service_name}/app/config/settings.py"
    ]
    
    for config_file in config_files:
        config_path = Path(config_file)
        if config_path.exists():
            print(f"📝 Updating {config_file}")
            
            with open(config_path, 'r') as f:
                content = f.read()
            
            # Add schema configuration
            schema_config = f'''
# Schema configuration for multi-tenant database
SCHEMA_NAME = "{schema_name}"

# Update search_path for PostgreSQL
async def set_schema_search_path(connection):
    """Set the search path to use the correct schema."""
    await connection.execute(f"SET search_path TO {schema_name}, public")
'''
            
            # Add schema config if not already present
            if "SCHEMA_NAME" not in content:
                content += schema_config
                
                with open(config_path, 'w') as f:
                    f.write(content)
                
                print(f"✅ Added schema configuration to {config_file}")
            else:
                print(f"ℹ️  Schema configuration already exists in {config_file}")

def main():
    """Update all services with schema configurations."""
    print("🔧 Updating database connections for schema-based deployment...")
    
    for service_name, schema_name in SCHEMA_MAPPINGS.items():
        print(f"\n📦 Processing {service_name} -> {schema_name} schema")
        update_database_config(service_name, schema_name)
    
    print("\n✅ Database connection updates completed!")
    print("\n📋 Next steps:")
    print("1. Review the updated configuration files")
    print("2. Test database connections locally")
    print("3. Proceed with deployment")

if __name__ == "__main__":
    main()