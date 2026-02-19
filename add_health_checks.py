#!/usr/bin/env python3
"""
Script to add health check endpoints to all services.
Run this script to automatically add health check routes to each service.
"""

import os
from pathlib import Path

# Health check route template
HEALTH_CHECK_ROUTE = '''
@router.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint for Render deployment."""
    return {
        "status": "healthy",
        "service": "{service_name}",
        "timestamp": datetime.now().isoformat()
    }
'''

# Services and their main route files
SERVICES = {
    "auth_service": "app/api/auth_routes.py",
    "users_service": "app/api/view_user_routes.py",  # Main user routes file
    "accounts_service": "app/api/account_routes.py",
    "transactions_service": "app/api/transaction_log_routes.py",  # Main transaction routes
    "aadhar_service": "app/api/aadhar_routes.py",
    "company_crv_service": "app/api/company_routes.py",
    "notification_service": "app/api/notification_routes.py",
    "central_payment_gateway_service": "app/api/payment_routes.py"
}

def add_health_check_to_service(service_name, route_file):
    """Add health check endpoint to a service route file."""
    service_path = Path(service_name)
    route_path = service_path / route_file
    
    if not route_path.exists():
        print(f"⚠️  Route file not found: {route_path}")
        return False
    
    # Read the current file
    with open(route_path, 'r') as f:
        content = f.read()
    
    # Check if health check already exists
    if "/health" in content:
        print(f"✅ Health check already exists in {service_name}")
        return True
    
    # Add datetime import if not present
    if "from datetime import datetime" not in content:
        # Find the import section and add datetime import
        lines = content.split('\n')
        import_added = False
        for i, line in enumerate(lines):
            if line.startswith('from ') or line.startswith('import '):
                if not import_added:
                    lines.insert(i, "from datetime import datetime")
                    import_added = True
                    break
        
        if not import_added:
            # Add at the beginning if no imports found
            lines.insert(0, "from datetime import datetime")
        
        content = '\n'.join(lines)
    
    # Add health check route at the end of the file
    health_route = HEALTH_CHECK_ROUTE.format(service_name=service_name.replace('_', '-'))
    content += health_route
    
    # Write back to file
    with open(route_path, 'w') as f:
        f.write(content)
    
    print(f"✅ Added health check to {service_name}")
    return True

def main():
    """Add health checks to all services."""
    print("🏥 Adding health check endpoints to all services...")
    
    success_count = 0
    for service_name, route_file in SERVICES.items():
        if add_health_check_to_service(service_name, route_file):
            success_count += 1
    
    print(f"\n✅ Successfully added health checks to {success_count}/{len(SERVICES)} services")
    
    if success_count < len(SERVICES):
        print("\n⚠️  Some services may need manual health check addition.")
        print("Add this route to any missing service:")
        print(HEALTH_CHECK_ROUTE.format(service_name="your-service-name"))

if __name__ == "__main__":
    main()