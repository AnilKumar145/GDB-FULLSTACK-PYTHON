# AWS Free Tier Deployment Plan (GDB)

This plan is optimized to stay within the **AWS Free Tier** (12-month trial and Always Free limits).

## 1. Architecture Choice (FREE TIER)
| Component | AWS Service | Why? |
| :--- | :--- | :--- |
| **Frontend** | **Amazon S3 + CloudFront** | S3 is free (5GB) and CloudFront offers 1TB transfer always free. |
| **Backend (Accounts)** | **Amazon EC2 (t2.micro / t3.micro)** | 750 hrs/month free. Using a single EC2 to run multiple containers saves cost vs ECS. |
| **Database** | **Amazon RDS (PostgreSQL t3.micro)** | 750 hrs/month free for 12 months. Much more reliable than a DB container on a small EC2. |
| **Image Registry** | **Amazon ECR** | 500MB storage free per month. |

## 2. Infrastructure Setup (Manual Steps)

### A. Database (RDS)
1. Go to **RDS Console** > Create Database.
2. Select **Standard Create** > **PostgreSQL**.
3. Under **Templates**, select **Free Tier**.
4. Settings: `DB instance identifier: gdb-prod-db`, `master username: postgres`.
5. Configuration: Choose `db.t3.micro`.
6. Connectivity: Ensure **Public Access is NO** (but allow your EC2 security group to connect).

### B. Compute (EC2)
1. Go to **EC2 Console** > Launch Instance.
2. Name: `GDB-App-Server`.
3. Image: **Amazon Linux 2023** (Free Tier eligible).
4. Instance Type: `t2.micro` or `t3.micro` (Free Tier).
5. Key Pair: Create or select one.
6. Security Group: Allow SSH (22), HTTP (80), and the Accounts Service Port (8001).
7. **User Data** (In Advanced Details):
   ```bash
   #!/bin/bash
   sudo yum update -y
   sudo yum install -y docker
   sudo service docker start
   sudo usermod -a -G docker ec2-user
   # Install Docker Compose
   sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
   sudo chmod +x /usr/local/bin/docker-compose
   ```

### C. Frontend (S3 + CloudFront)
1. Create S3 Bucket (e.g., `gdb-frontend-app`).
2. Enable Static Website Hosting.
3. Create a CloudFront Distribution pointing to the S3 bucket.

## 3. GitLab CI/CD Pipeline Update

The `.gitlab-ci.yml` must now:
1. Build and Push to ECR.
2. SSH into the EC2 instance and run `docker-compose up -d`.

## 4. Cost Management Tips
- **Monitor ECR**: Keep only the `latest` image to stay under the 500MB limit.
- **Microservice Management**: Since a t3.micro only has 1GB RAM, we will run the accounts service and frontend (via Nginx) on the same instance if you want to keep costs to ZERO.
- **RDS**: Ensure you only stay on the `t3.micro` or `t2.micro` instance type.
