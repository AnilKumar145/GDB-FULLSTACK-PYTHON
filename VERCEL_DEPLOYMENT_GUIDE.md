# GDB Banking Application - Deployment Guide

## Why Not Vercel?

Vercel is optimized for frontend applications and serverless functions, not microservices architectures. Your GDB application has:

- 8 separate FastAPI microservices
- Multiple PostgreSQL databases
- Complex inter-service communication
- Docker-based deployment

These requirements don't align well with Vercel's serverless model.

## Recommended Deployment Options

### Option 1: AWS Free Tier (Recommended)
Your codebase is already configured for AWS deployment.

**Architecture:**
- Frontend: S3 + CloudFront
- Backend: EC2 t2.micro with Docker Compose
- Database: RDS PostgreSQL t3.micro
- Registry: ECR

**Cost:** Free for 12 months (AWS Free Tier)

### Option 2: Railway
Modern platform-as-a-service for full-stack applications.

**Architecture:**
- Each service deployed separately
- Managed PostgreSQL
- Automatic HTTPS and scaling

**Cost:** $5/month after free tier

### Option 3: Render
Similar to Railway with generous free tier.

**Architecture:**
- Web services for each microservice
- Managed PostgreSQL
- Static site for frontend

**Cost:** Free tier available

## AWS Deployment Steps (Recommended)

### Prerequisites
1. AWS Account with Free Tier
2. GitLab account (you already have CI/CD configured)
3. Domain name (optional)

### Step 1: Set up AWS Infrastructure

#### 1.1 Create RDS Database
```bash
# Create RDS PostgreSQL instance
aws rds create-db-instance \
  --db-instance-identifier gdb-prod-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --master-username postgres \
  --master-user-password YourSecurePassword123 \
  --allocated-storage 20 \
  --vpc-security-group-ids sg-xxxxxxxxx
```

#### 1.2 Create EC2 Instance
```bash
# Launch EC2 instance
aws ec2 run-instances \
  --image-id ami-0abcdef1234567890 \
  --count 1 \
  --instance-type t2.micro \
  --key-name your-key-pair \
  --security-group-ids sg-xxxxxxxxx \
  --user-data file://user-data.sh
```

#### 1.3 Create ECR Repositories
```bash
# Create ECR repositories for each service
aws ecr create-repository --repository-name accounts-service
aws ecr create-repository --repository-name transactions-service
aws ecr create-repository --repository-name users-service
aws ecr create-repository --repository-name auth-service
aws ecr create-repository --repository-name aadhar-service
aws ecr create-repository --repository-name company-crv-service
aws ecr create-repository --repository-name notification-service
aws ecr create-repository --repository-name payment-gateway-service
aws ecr create-repository --repository-name frontend
```

### Step 2: Configure Environment Variables

Create production environment files for each service:

#### accounts_service/.env.prod
```env
ENVIRONMENT=production
DEBUG=False
PORT=8001
DATABASE_URL=postgresql://postgres:YourPassword@your-rds-endpoint:5432/gdb_accounts_db
JWT_SECRET_KEY=your-production-jwt-secret
PIN_ENCRYPTION_KEY=your-production-pin-key
ACCOUNTS_SERVICE_URL=http://localhost:8001
TRANSACTIONS_SERVICE_URL=http://localhost:8002
USERS_SERVICE_URL=http://localhost:8003
AUTH_SERVICE_URL=http://localhost:8004
AADHAR_SERVICE_URL=http://localhost:8005
COMPANY_SERVICE_URL=http://localhost:8006
NOTIFICATION_SERVICE_URL=http://localhost:8007
PAYMENT_GATEWAY_SERVICE_URL=http://localhost:8008
LOG_LEVEL=INFO
```

### Step 3: Create Docker Compose for Production

#### docker-compose.prod.yml
```yaml
version: '3.8'

services:
  auth-service:
    image: ${ECR_REGISTRY}/auth-service:latest
    ports:
      - "8004:8004"
    env_file:
      - ./auth_service/.env.prod
    restart: unless-stopped

  users-service:
    image: ${ECR_REGISTRY}/users-service:latest
    ports:
      - "8003:8003"
    env_file:
      - ./users_service/.env.prod
    depends_on:
      - auth-service
    restart: unless-stopped

  accounts-service:
    image: ${ECR_REGISTRY}/accounts-service:latest
    ports:
      - "8001:8001"
    env_file:
      - ./accounts_service/.env.prod
    depends_on:
      - auth-service
      - users-service
    restart: unless-stopped

  transactions-service:
    image: ${ECR_REGISTRY}/transactions-service:latest
    ports:
      - "8002:8002"
    env_file:
      - ./transactions_service/.env.prod
    depends_on:
      - auth-service
      - accounts-service
    restart: unless-stopped

  aadhar-service:
    image: ${ECR_REGISTRY}/aadhar-service:latest
    ports:
      - "8005:8005"
    env_file:
      - ./aadhar_service/.env.prod
    restart: unless-stopped

  company-crv-service:
    image: ${ECR_REGISTRY}/company-crv-service:latest
    ports:
      - "8006:8006"
    env_file:
      - ./company_crv_service/.env.prod
    restart: unless-stopped

  notification-service:
    image: ${ECR_REGISTRY}/notification-service:latest
    ports:
      - "8007:8007"
    env_file:
      - ./notification_service/.env.prod
    restart: unless-stopped

  payment-gateway-service:
    image: ${ECR_REGISTRY}/payment-gateway-service:latest
    ports:
      - "8008:8008"
    env_file:
      - ./payment_gateway_service/.env.prod
    restart: unless-stopped

  frontend:
    image: ${ECR_REGISTRY}/frontend:latest
    ports:
      - "80:80"
    restart: unless-stopped
```

### Step 4: Update GitLab CI/CD

Your existing `.gitlab-ci.yml` needs to be expanded to build all services:

```yaml
variables:
  AWS_DEFAULT_REGION: "us-east-1"
  ECR_REGISTRY: "${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_DEFAULT_REGION}.amazonaws.com"

stages:
  - build
  - deploy

.build_template:
  image: docker:24.0.5
  services:
    - docker:24.0.5-dind
  before_script:
    - apk add --no-cache aws-cli
    - aws ecr get-login-password --region $AWS_DEFAULT_REGION | docker login --username AWS --password-stdin $ECR_REGISTRY

# Build all services
build-auth-service:
  stage: build
  extends: .build_template
  script:
    - docker build -t $ECR_REGISTRY/auth-service:$CI_COMMIT_SHORT_SHA -t $ECR_REGISTRY/auth-service:latest ./auth_service
    - docker push $ECR_REGISTRY/auth-service:$CI_COMMIT_SHORT_SHA
    - docker push $ECR_REGISTRY/auth-service:latest

build-users-service:
  stage: build
  extends: .build_template
  script:
    - docker build -t $ECR_REGISTRY/users-service:$CI_COMMIT_SHORT_SHA -t $ECR_REGISTRY/users-service:latest ./users_service
    - docker push $ECR_REGISTRY/users-service:$CI_COMMIT_SHORT_SHA
    - docker push $ECR_REGISTRY/users-service:latest

# ... (repeat for all 8 services)

deploy-to-ec2:
  stage: deploy
  image: alpine:latest
  before_script:
    - apk add --no-cache openssh-client aws-cli
    - eval $(ssh-agent -s)
    - echo "$EC2_SSH_PRIVATE_KEY" | tr -d '\r' | ssh-add -
    - mkdir -p ~/.ssh
    - chmod 700 ~/.ssh
    - echo "$EC2_HOST_KEY" >> ~/.ssh/known_hosts
  script:
    - |
      ssh $EC2_USER@$EC2_HOST << EOF
        # Login to ECR
        aws ecr get-login-password --region $AWS_DEFAULT_REGION | docker login --username AWS --password-stdin $ECR_REGISTRY
        
        # Pull all images
        docker pull $ECR_REGISTRY/auth-service:latest
        docker pull $ECR_REGISTRY/users-service:latest
        docker pull $ECR_REGISTRY/accounts-service:latest
        docker pull $ECR_REGISTRY/transactions-service:latest
        docker pull $ECR_REGISTRY/aadhar-service:latest
        docker pull $ECR_REGISTRY/company-crv-service:latest
        docker pull $ECR_REGISTRY/notification-service:latest
        docker pull $ECR_REGISTRY/payment-gateway-service:latest
        docker pull $ECR_REGISTRY/frontend:latest
        
        # Stop existing containers
        docker-compose -f docker-compose.prod.yml down
        
        # Start new containers
        export ECR_REGISTRY=$ECR_REGISTRY
        docker-compose -f docker-compose.prod.yml up -d
        
        # Clean up old images
        docker image prune -af
      EOF
```

### Step 5: Database Setup

Create all required databases on your RDS instance:

```sql
-- Connect to your RDS instance and create databases
CREATE DATABASE gdb_auth_db;
CREATE DATABASE gdb_accounts_db;
CREATE DATABASE gdb_transactions_db;
CREATE DATABASE gdb_users_db;
CREATE DATABASE gdb_aadhar_db;
CREATE DATABASE gdb_company_crv_db;
CREATE DATABASE gdb_notification_db;
CREATE DATABASE gdb_payment_gateway_db;
```

### Step 6: Frontend Configuration

Update your frontend environment for production:

#### frontend/.env.production
```env
VITE_APP_NAME=GDB Banking
VITE_APP_VERSION=1.0.0
VITE_ACCOUNTS_SERVICE_URL=http://your-ec2-public-ip:8001
VITE_TRANSACTIONS_SERVICE_URL=http://your-ec2-public-ip:8002
VITE_USERS_SERVICE_URL=http://your-ec2-public-ip:8003
VITE_AUTH_SERVICE_URL=http://your-ec2-public-ip:8004
VITE_AADHAR_SERVICE_URL=http://your-ec2-public-ip:8005
VITE_COMPANY_CRV_SERVICE_URL=http://your-ec2-public-ip:8006
VITE_NOTIFICATION_SERVICE_URL=http://your-ec2-public-ip:8007
VITE_PAYMENT_GATEWAY_URL=http://your-ec2-public-ip:8008
```

## Alternative: Railway Deployment

If you prefer a simpler deployment process:

### Step 1: Install Railway CLI
```bash
npm install -g @railway/cli
railway login
```

### Step 2: Create Railway Project
```bash
railway new gdb-banking
cd gdb-banking
```

### Step 3: Deploy Each Service
```bash
# Deploy each service separately
railway up --service auth-service --dockerfile ./auth_service/Dockerfile
railway up --service users-service --dockerfile ./users_service/Dockerfile
railway up --service accounts-service --dockerfile ./accounts_service/Dockerfile
# ... repeat for all services
```

### Step 4: Add PostgreSQL
```bash
railway add postgresql
```

### Step 5: Configure Environment Variables
Set environment variables in Railway dashboard for each service.

## Cost Comparison

| Platform | Monthly Cost | Pros | Cons |
|----------|-------------|------|------|
| AWS Free Tier | $0 (12 months) | Full control, scalable | Setup complexity |
| Railway | $5+ | Easy deployment | Limited free tier |
| Render | $0-7+ | Good free tier | Performance limits |
| Vercel | Not suitable | - | Doesn't support microservices |

## Recommendation

**Use AWS Free Tier deployment** as your codebase is already configured for it. This gives you:

1. 12 months of free hosting
2. Full control over your infrastructure
3. Proper database support
4. Existing CI/CD pipeline compatibility
5. Production-ready architecture

Would you like me to help you set up the AWS deployment step by step?