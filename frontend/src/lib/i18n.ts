export type Locale = "en" | "hi";

export const dictionary: Record<Locale, Record<string, string>> = {
  en: {
    commandCenter: "AI Command Center",
    whatsappCrm: "WhatsApp CRM Workspace",
    gstBilling: "GST Billing Center",
    customers: "Customer Management",
    analytics: "Analytics Center",
    verifyOtp: "Verify OTP",
  },
  hi: {
    commandCenter: "AI Command Center",
    whatsappCrm: "WhatsApp CRM Workspace",
    gstBilling: "GST Billing Center",
    customers: "Customer Management",
    analytics: "Analytics Center",
    verifyOtp: "OTP सत्यापित करें",
  },
};

export function t(locale: Locale, key: string) {
  return dictionary[locale]?.[key] ?? dictionary.en[key] ?? key;
}
