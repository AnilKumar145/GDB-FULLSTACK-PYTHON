# GDB Banking Application - Render Deployment Guide

## Why Render?

Render is perfect for your microservices architecture because it:
- Supports multiple services in one project
- Provides managed PostgreSQL databases
- Has generous free tier (750 hours/month per service)
- Automatic HTTPS and custom domains
- Git-based deployments
- Environment variable management
- Health checks and auto-scaling

## Architecture Overview

**Services to Deploy:**
1. **PostgreSQL Database** (Managed)
2. **Auth Service** (Web Service - Port 8004)
3. **Users Service** (Web Service - Port 8003)
4. **Accounts Service** (Web Service - Port 8001)
5. **Transactions Service** (Web Service - Port 8002)
6. **Aadhar Service** (Web Service - Port 8005)
7. **Company CRV Service** (Web Service - Port 8006)
8. **Notification Service** (Web Service - Port 8007)
9. **Payment Gateway Service** (Web Service - Port 8008)
10. **Frontend** (Static Site)

## Step-by-Step Deployment

### Step 1: Prepare Your Repository

First, let's create the necessary configuration files for Render.

#### 1.1 Create render.yaml (Infrastructure as Code)
This file defines all your services and their configurations.

#### 1.2 Update Dockerfiles
Ensure all services have proper Dockerfiles (they already do).

#### 1.3 Create Production Environment Files
We'll create .env.render files for each service.

### Step 2: Sign Up and Connect Repository

1. Go to [render.com](https://render.com) and sign up
2. Connect your GitHub/GitLab repository
3. Render will automatically detect your services

### Step 3: Database Setup

Render will create a managed PostgreSQL instance that all services will share.

### Step 4: Service Configuration

Each service will be configured with:
- Build and start commands
- Environment variables
- Health check endpoints
- Auto-deploy settings

## Cost Breakdown (Free Tier)

| Service | Free Tier Limit | Monthly Cost |
|---------|----------------|--------------|
| PostgreSQL | 1GB storage, 1 month free | $7/month after |
| Web Services (9) | 750 hours each | Free |
| Static Site (1) | Unlimited | Free |
| **Total** | **First month free** | **$7/month** |

## Configuration Files

Let me create all the necessary configuration files for your deployment.