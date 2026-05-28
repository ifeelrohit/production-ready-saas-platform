from app.db.mongo import db


async def ensure_indexes():
    await db.users.create_index("mobile", unique=True)
    await db.customers.create_index([("business_id", 1), ("mobile", 1)])
    await db.customers.create_index([("business_id", 1), ("gstin", 1)])
    await db.whatsappMessages.create_index([("business_id", 1), ("customer_id", 1), ("created_at", -1)])
    await db.invoices.create_index([("business_id", 1), ("invoice_number", 1)], unique=True)
    await db.payments.create_index([("business_id", 1), ("invoice_id", 1)])
    await db.auditLogs.create_index([("business_id", 1), ("created_at", -1)])
