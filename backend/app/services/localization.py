INDIAN_STATES = {
    "AP": "Andhra Pradesh", "AR": "Arunachal Pradesh", "AS": "Assam", "BR": "Bihar",
    "CG": "Chhattisgarh", "GA": "Goa", "GJ": "Gujarat", "HR": "Haryana",
    "HP": "Himachal Pradesh", "JH": "Jharkhand", "KA": "Karnataka", "KL": "Kerala",
    "MP": "Madhya Pradesh", "MH": "Maharashtra", "MN": "Manipur", "ML": "Meghalaya",
    "MZ": "Mizoram", "NL": "Nagaland", "OD": "Odisha", "PB": "Punjab",
    "RJ": "Rajasthan", "SK": "Sikkim", "TN": "Tamil Nadu", "TS": "Telangana",
    "TR": "Tripura", "UP": "Uttar Pradesh", "UK": "Uttarakhand", "WB": "West Bengal",
    "AN": "Andaman and Nicobar Islands", "CH": "Chandigarh",
    "DN": "Dadra and Nagar Haveli and Daman and Diu", "DL": "Delhi",
    "JK": "Jammu and Kashmir", "LA": "Ladakh", "LD": "Lakshadweep", "PY": "Puducherry",
}

PINCODE_DIRECTORY = {
    "452001": {"city": "Indore", "state": "Madhya Pradesh", "state_code": "MP"},
    "395003": {"city": "Surat", "state": "Gujarat", "state_code": "GJ"},
    "641001": {"city": "Coimbatore", "state": "Tamil Nadu", "state_code": "TN"},
    "302001": {"city": "Jaipur", "state": "Rajasthan", "state_code": "RJ"},
    "226001": {"city": "Lucknow", "state": "Uttar Pradesh", "state_code": "UP"},
}


def format_inr(amount: float) -> str:
    value = round(amount)
    sign = "-" if value < 0 else ""
    value = abs(value)
    raw = str(value)
    if len(raw) <= 3:
        return f"{sign}₹{raw}"
    head, tail = raw[:-3], raw[-3:]
    groups = []
    while len(head) > 2:
        groups.insert(0, head[-2:])
        head = head[:-2]
    if head:
        groups.insert(0, head)
    return f"{sign}₹{','.join(groups)},{tail}"


def lookup_pincode(pin: str) -> dict:
    return PINCODE_DIRECTORY.get(pin, {"city": None, "state": None, "state_code": None})
