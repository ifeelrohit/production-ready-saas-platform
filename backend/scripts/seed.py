import asyncio
from datetime import datetime, timezone

from app.db.mongo import db

BUSINESS_ID = "biz_demo"


async def seed():
    await db.users.delete_many({"business_id": BUSINESS_ID})
    await db.customers.delete_many({"business_id": BUSINESS_ID})
    await db.whatsappMessages.delete_many({"business_id": BUSINESS_ID})
    await db.invoices.delete_many({"business_id": BUSINESS_ID})
    await db.payments.delete_many({"business_id": BUSINESS_ID})
    await db.gstReports.delete_many({"business_id": BUSINESS_ID})
    await db.campaigns.delete_many({"business_id": BUSINESS_ID})
    await db.analytics.delete_many({"business_id": BUSINESS_ID})
    await db.notifications.delete_many({"business_id": BUSINESS_ID})
    await db.subscriptions.delete_many({"business_id": BUSINESS_ID})
    await db.auditLogs.delete_many({"business_id": BUSINESS_ID})

    users = [
        {"name": "Aarav Sharma", "mobile": "9876543210", "role": "Business Owner"},
        {"name": "Neha Jain", "mobile": "9876543211", "role": "Sales Manager"},
        {"name": "Imran Khan", "mobile": "9876543212", "role": "Sales Executive"},
        {"name": "Priya Iyer", "mobile": "9876543213", "role": "Accountant"},
    ]
    await db.users.insert_many([{**user, "business_id": BUSINESS_ID, "status": "active", "created_at": datetime.now(timezone.utc)} for user in users])

    customers = [
        {"name": "Mahavir Traders", "mobile": "9000011111", "city": "Indore", "state": "Madhya Pradesh", "gstin": "23ABCDE1234F1Z5", "category": "Electrical wholesale", "tags": ["hot-lead", "gst-buyer"]},
        {"name": "Om Packaging Works", "mobile": "9000022222", "city": "Surat", "state": "Gujarat", "gstin": "24ABCDE1234F1Z3", "category": "Packaging manufacturer", "tags": ["overdue", "repeat"]},
        {"name": "Shree Balaji Distributors", "mobile": "9000033333", "city": "Jaipur", "state": "Rajasthan", "gstin": "08ABCDE1234F1Z2", "category": "FMCG distributor", "tags": ["bulk-order"]},
        {"name": "Kaveri Textiles", "mobile": "9000044444", "city": "Coimbatore", "state": "Tamil Nadu", "gstin": "33ABCDE1234F1Z1", "category": "Textile trading", "tags": ["template-approved"]},
        {"name": "Royal Agro Solutions", "mobile": "9000055555", "city": "Lucknow", "state": "Uttar Pradesh", "gstin": "09ABCDE1234F1Z7", "category": "Agri inputs", "tags": ["collection"]},
    ]
    customer_result = await db.customers.insert_many([
        {**customer, "business_id": BUSINESS_ID, "created_at": datetime.now(timezone.utc)} for customer in customers
    ])

    customer_ids = [str(item) for item in customer_result.inserted_ids]
    await db.whatsappMessages.insert_many([
        {"business_id": BUSINESS_ID, "customer_id": customer_ids[0], "direction": "inbound", "body": "Can you send final rate with GST invoice?", "status": "read", "label": "Quote requested", "created_at": datetime.now(timezone.utc)},
        {"business_id": BUSINESS_ID, "customer_id": customer_ids[1], "direction": "outbound", "body": "Sharing Razorpay UPI payment link for pending invoice.", "status": "delivered", "label": "Payment pending", "created_at": datetime.now(timezone.utc)},
        {"business_id": BUSINESS_ID, "customer_id": customer_ids[2], "direction": "inbound", "body": "Please reserve next FMCG batch for Jaipur route.", "status": "read", "label": "Repeat buyer", "created_at": datetime.now(timezone.utc)},
    ])

    invoices = [
        {"invoice_number": "VAI/2026/0001", "customer_id": customer_ids[0], "subtotal": 105932, "tax_total": 19068, "grand_total": 125000, "status": "pending", "hsn": "8536"},
        {"invoice_number": "VAI/2026/0002", "customer_id": customer_ids[1], "subtotal": 62627, "tax_total": 11373, "grand_total": 74000, "status": "pending", "hsn": "3923"},
        {"invoice_number": "VAI/2026/0003", "customer_id": customer_ids[2], "subtotal": 228000, "tax_total": 0, "grand_total": 228000, "status": "paid", "hsn": "1006"},
    ]
    invoice_result = await db.invoices.insert_many([
        {**invoice, "business_id": BUSINESS_ID, "created_at": datetime.now(timezone.utc)} for invoice in invoices
    ])

    await db.payments.insert_many([
        {"business_id": BUSINESS_ID, "invoice_id": str(invoice_result.inserted_ids[0]), "provider": "Razorpay", "method": "UPI", "amount": 125000, "status": "link_sent"},
        {"business_id": BUSINESS_ID, "invoice_id": str(invoice_result.inserted_ids[2]), "provider": "Razorpay", "method": "UPI", "amount": 228000, "status": "paid"},
    ])
    await db.gstReports.insert_one({"business_id": BUSINESS_ID, "period": "2026-05", "taxable_value": 396559, "gst_payable": 30441, "status": "draft"})
    await db.campaigns.insert_one({"business_id": BUSINESS_ID, "name": "May Payment Nudges", "template_name": "payment_reminder_upi", "segment": "overdue", "status": "scheduled"})
    await db.analytics.insert_one({"business_id": BUSINESS_ID, "whatsapp_to_invoice": 31.4, "invoice_to_payment": 68.2, "avg_collection_days": 6.7})
    await db.subscriptions.insert_one({"business_id": BUSINESS_ID, "plan": "Growth Vyapar", "price": 999, "currency": "INR", "status": "trial"})
    await db.auditLogs.insert_one({"business_id": BUSINESS_ID, "action": "seed_demo_data", "actor": "system", "created_at": datetime.now(timezone.utc)})

    print("Seeded VyaparAI CRM demo data")


if __name__ == "__main__":
    asyncio.run(seed())
