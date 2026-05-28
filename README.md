# VyaparAI CRM

AI-powered WhatsApp CRM + GST Automation platform for Indian MSMEs.

## Stack

- Frontend: React, Vite, Tailwind CSS, shadcn-style UI primitives
- Backend: FastAPI
- Database: MongoDB
- Auth: Mobile-number-first OTP with MSG91 adapter, JWT sessions, RBAC
- WhatsApp: Business API provider adapter for Gupshup or AiSensy
- Payments: Razorpay only
- Deployment: Docker Compose and Render blueprint

## Run Locally

```bash
docker compose up --build
```

Frontend: http://localhost:5173  
Backend docs: http://localhost:8000/api/docs

Seed demo data:

```bash
docker compose exec backend python scripts/seed.py
```

Development OTP is `123456`.

## Product Modules

- AI Command Center
- WhatsApp CRM Workspace
- GST Billing Center
- Customer Management
- Analytics Center

## Mongo Collections

`users`, `customers`, `whatsappMessages`, `invoices`, `payments`, `gstReports`, `campaigns`, `analytics`, `notifications`, `subscriptions`, `auditLogs`

## Plans

- ₹499/month
- ₹999/month
- ₹2,499/month

## Production Notes

Replace `.env.example` values with production secrets before deployment. MSG91, Gupshup/AiSensy, Razorpay, and future LLM providers are isolated behind service adapters so the MVP can run in mocked development mode and graduate to live providers without rewriting module APIs.
