import {
  BarChart3,
  Bot,
  Boxes,
  Building2,
  CircleDollarSign,
  FileText,
  Gauge,
  IndianRupee,
  MessageCircle,
  ShieldCheck,
  Sparkles,
  Users,
} from "lucide-react";

export const modules = [
  { id: "command", label: "AI Command", icon: Gauge },
  { id: "whatsapp", label: "WhatsApp CRM", icon: MessageCircle },
  { id: "gst", label: "GST Billing", icon: IndianRupee },
  { id: "customers", label: "Customers", icon: Users },
  { id: "analytics", label: "Analytics", icon: BarChart3 },
];

export const businesses = [
  { name: "Mahavir Traders", city: "Indore", state: "Madhya Pradesh", category: "Electrical wholesale", revenue: 1250000, health: 91 },
  { name: "Om Packaging Works", city: "Surat", state: "Gujarat", category: "Packaging manufacturer", revenue: 840000, health: 82 },
  { name: "Shree Balaji Distributors", city: "Jaipur", state: "Rajasthan", category: "FMCG distributor", revenue: 1850000, health: 88 },
  { name: "Kaveri Textiles", city: "Coimbatore", state: "Tamil Nadu", category: "Textile trading", revenue: 975000, health: 79 },
  { name: "Royal Agro Solutions", city: "Lucknow", state: "Uttar Pradesh", category: "Agri inputs", revenue: 1425000, health: 86 },
];

export const conversations = [
  { customer: "Amit Hardware", city: "Indore", label: "Quote requested", unread: 3, score: 92, amount: 125000, intent: "Ready for GST invoice" },
  { customer: "Navkar Mart", city: "Surat", label: "Payment pending", unread: 1, score: 84, amount: 74000, intent: "Needs collection reminder" },
  { customer: "Meena Agencies", city: "Jaipur", label: "Repeat buyer", unread: 0, score: 76, amount: 228000, intent: "Ask for reorder" },
];

export const invoices = [
  { id: "VAI/2026/0001", customer: "Amit Hardware", hsn: "8536", taxable: 105932, gst: 19068, total: 125000, status: "Payment link sent" },
  { id: "VAI/2026/0002", customer: "Navkar Mart", hsn: "3923", taxable: 62627, gst: 11373, total: 74000, status: "Overdue 6 days" },
  { id: "VAI/2026/0003", customer: "Meena Agencies", hsn: "1006", taxable: 228000, gst: 0, total: 228000, status: "Paid by UPI" },
];

export const insights = [
  { icon: Sparkles, title: "AI follow-up window", value: "11:30 AM", detail: "Best time to recover ₹3,42,000 from 8 warm customers." },
  { icon: FileText, title: "GST filing pulse", value: "92%", detail: "6 Razorpay payments need invoice reconciliation." },
  { icon: Bot, title: "Smart replies used", value: "318", detail: "Saved roughly 14 team hours this week." },
  { icon: ShieldCheck, title: "Compliance posture", value: "Good", detail: "HSN/SAC coverage is complete for top-selling items." },
];

export const activity = [
  { icon: MessageCircle, text: "WhatsApp template approved for payment reminder", time: "4 min" },
  { icon: CircleDollarSign, text: "Razorpay link opened by Amit Hardware", time: "12 min" },
  { icon: Building2, text: "PIN 395003 mapped to Surat, Gujarat", time: "21 min" },
  { icon: Boxes, text: "HSN 3923 selected for packaging invoice", time: "38 min" },
];
