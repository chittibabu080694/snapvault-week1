# SnapVault — Cloud Photo Gallery (Week 1)

A static photo gallery web application hosted on **Amazon S3** as part of the **Week 1** milestone of the [SkillMe](https://www.skill-me-intern.in/internships/cloud-aws) AWS Cloud Internship.

## Live Demo
- **S3 Website Endpoint:** `http://snapvault-gallery-cb-2026.s3-website.ap-south-1.amazonaws.com`
*(Note: Double-check this URL against your S3 bucket's **Properties → Static website hosting** endpoint and update if needed.)*

## Screenshot
![SnapVault Photo Gallery Screenshot](./screenshot.png)
*(Replace `./screenshot.png` with the actual filename of your screenshot — make sure to hide/blur your AWS Account ID, access keys, and billing details before uploading!)*

## What Was Built & Configured
- **Secure AWS Account Setup:** Enabled Multi-Factor Authentication (MFA) on the root user and switched to an MFA-protected IAM Admin user (`admin-dev`) in the **`ap-south-1` (Mumbai)** region.
- **Cost Management:** Created an AWS Budgets alert (Zero-spend / $1 monthly budget) with email notifications to prevent unexpected charges.
- **Amazon S3 Static Hosting:** Created the `snapvault-gallery-cb-2026` bucket, configured public read access via a Bucket Policy, and enabled Static Website Hosting pointing to `index.html`.
- **Frontend Gallery:** Built a responsive photo gallery using HTML, CSS, and JavaScript that dynamically loads images from `photos.json`, including an interactive lightbox viewer with Next/Previous controls.
- **AWS CLI / CloudShell Deployment:** Uploaded and synced project files directly to S3 using:
  ```bash
  aws s3 sync . s3://snapvault-gallery-cb-2026 --exclude ".git/*" --exclude "README.md"


# SnapVault — Cloud Photo Gallery (Week 1 & Week 2)

A serverless photo gallery and direct-to-S3 upload web application built as part of the **SkillMe Cloud & AWS Internship**.

## Live Demo
- **S3 Static Website:** http://snapvault-gallery-cb-2026.s3-website.ap-south-1.amazonaws.com
- **API Endpoint:** `POST https://pu5n16yie8.execute-api.ap-south-1.amazonaws.com/upload-url`

## Architecture Overview
```text
Browser (index.html on S3)
   │
   ├── 1. POST /upload-url ──▶ API Gateway (HTTP API) ──▶ Lambda (get-upload-url, Python 3.12)
   │                                                               │
   │ ◀── 2. Presigned PUT URL (expires in 5 min) ──────────────────┘
   │
   └── 3. PUT <file> ────────▶ Private S3 Bucket (snapvault-uploads-chitti/uploads/)

What Was Built
Week 1 — Safe AWS Setup & Static Gallery
Secured the AWS account with MFA on root and switched to an MFA-protected IAM user (admin-dev) in ap-south-1 (Mumbai).

Configured an AWS Budgets alert with email notifications to monitor costs.

Hosted a responsive photo gallery (index.html, photos.json, photos/) on Amazon S3 Static Website Hosting with a lightbox viewer.

Deployed files to S3 using AWS CloudShell / CLI (aws s3 sync).

Week 2 — Direct Uploads with Presigned URLs & Lambda
Private Uploads Bucket: Created snapvault-uploads-chitti with Block all public access enabled and a strict CORS rule allowing PUT requests from the gallery origin.

AWS Lambda (get-upload-url): Wrote a Python 3.12 function using boto3 and the UPLOAD_BUCKET environment variable to generate unique, short-lived presigned put_object URLs under uploads/<uuid>.<ext>.

Least-Privilege IAM: Attached an inline policy granting the Lambda execution role only s3:PutObject access to the uploads bucket.

Amazon API Gateway (HTTP API): Configured POST /upload-url with CORS enabled to connect the frontend to Lambda.

Frontend Uploader: Added a file picker and uploadPhoto() JavaScript workflow in index.html to request a presigned URL and upload images directly to S3 via PUT
