"""
analyzer.py

Rule-based scam indicator analyzer for scholarship and job messages.
All detection logic is broken into small, easy-to-read functions with no external APIs
and no machine learning.
"""

import re
from rules import RED_FLAG_RULES

# Common harmless acronyms that may appear in uppercase inside genuine messages.
ALLOWED_UPPERCASE_WORDS = {
    "CNIC",
    "IBAN",
    "IELTS",
    "TOEFL",
    "STEM",
    "MBBS",
    "BSCS",
    "HTML",
    "HTTP",
    "HTTPS",
    "ZOOM",
    "USA",
    "UAE",
}


# Clean up extra whitespace in the text while preserving capitalization and punctuation.
def normalize_text(text):
    if not text:
        return ""
    return " ".join(text.split())


# Search lowercase text for any keyword or phrase using non-word boundaries so short words like "otp" do not match inside longer words.
def find_keyword_matches(text_lower, keywords):
    matches = []
    for keyword in keywords:
        # (?<!\w) and (?!\w) ensure the phrase is not part of a larger word
        # while still supporting symbols such as "%" in "100% selection".
        pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"
        if re.search(pattern, text_lower):
            matches.append(keyword)
    return matches


# Build a single result dictionary for one red-flag category when matches are found.
def build_finding(category_id, matches):
    rule = RED_FLAG_RULES[category_id]
    return {
        "category_id": category_id,
        "label": rule["label"],
        "weight": rule["weight"],
        "explanation": rule["explanation"],
        "matches": matches,
    }


# Check any keyword-only red-flag category and return a finding dictionary if any phrase matches.
def check_keyword_category(text, category_id):
    rule = RED_FLAG_RULES[category_id]
    matches = find_keyword_matches(text.lower(), rule["keywords"])
    if matches:
        return build_finding(category_id, matches)
    return None


# Check the message for requests asking for fees, deposits, or money transfers.
def check_money_requests(text):
    return check_keyword_category(text, "money_requests")


# Check the message for unrealistic promises such as guaranteed visas or effortless income.
def check_unrealistic_promises(text):
    return check_keyword_category(text, "unrealistic_promises")


# Check the message for urgent deadlines or pressure tactics.
def check_pressure_and_urgency(text):
    return check_keyword_category(text, "pressure_and_urgency")


# Find email addresses in the text that belong to free public providers (Gmail, Yahoo, Hotmail, etc.).
def find_free_emails(text):
    free_domains = RED_FLAG_RULES["suspicious_contact"]["free_email_domains"]
    email_pattern = r"[a-zA-Z0-9._%+-]+@([a-zA-Z0-9.-]+\.[a-zA-Z]{2,})"
    found_emails = []

    for match in re.finditer(email_pattern, text):
        full_email = match.group(0)
        domain = match.group(1).lower()
        if domain in free_domains and full_email not in found_emails:
            found_emails.append(full_email)

    return found_emails


# Look for personal mobile phone numbers (for example +92 300 1234567 or 0300-1234567).
def find_personal_phone_numbers(text):
    phone_patterns = [
        # Pakistani mobile format: 03XX-XXXXXXX or +92 3XX XXXXXXX
        r"(?:\+92[\s-]?|0)3\d{2}[\s-]?\d{7}\b",
        # General international mobile format with country code, e.g. +44 7700 900123
        r"\+\d{1,3}[\s-]?\d{2,4}[\s-]?\d{3,4}[\s-]?\d{3,4}\b",
    ]
    found_numbers = []

    for pattern in phone_patterns:
        for match in re.finditer(pattern, text):
            number = match.group(0).strip()
            if number not in found_numbers:
                found_numbers.append(number)

    return found_numbers


# Check for suspicious contact methods: WhatsApp/Telegram phrases, free email domains, and mobile numbers.
def check_suspicious_contact(text):
    rule = RED_FLAG_RULES["suspicious_contact"]
    matches = find_keyword_matches(text.lower(), rule["keywords"])
    matches.extend(find_free_emails(text))
    matches.extend(find_personal_phone_numbers(text))

    if matches:
        return build_finding("suspicious_contact", matches)
    return None


# Check if the message asks for sensitive documents, bank details, passwords, or OTP codes.
def check_sensitive_info(text):
    return check_keyword_category(text, "sensitive_info")


# Count words written completely in capital letters (at least 4 letters) excluding allowed acronyms.
def count_all_caps_words(text):
    words = re.findall(r"\b[A-Z]{4,}\b", text)
    suspicious_caps = [word for word in words if word not in ALLOWED_UPPERCASE_WORDS]
    return suspicious_caps


# Check for poor writing quality: spelling mistakes, repeated exclamation marks, or excessive capital letters.
def check_poor_writing(text):
    rule = RED_FLAG_RULES["poor_writing"]
    matches = find_keyword_matches(text.lower(), rule["keywords"])

    if re.search(r"!{2,}", text):
        matches.append("repeated exclamation marks (!!)")

    if re.search(r"\?{3,}", text):
        matches.append("repeated question marks (???)")

    caps_words = count_all_caps_words(text)
    if len(caps_words) >= 3:
        matches.append(f"excessive capital letters ({', '.join(caps_words[:3])})")

    if matches:
        return build_finding("poor_writing", matches)
    return None


# Check if the message claims you were selected even though you never applied.
def check_unsolicited_offers(text):
    return check_keyword_category(text, "unsolicited_offers")


# Convert a numeric risk score (0 to 100) into a plain-language risk level and CSS badge class.
def calculate_risk_level(score):
    if score >= 55:
        return "High", "risk-high"
    if score >= 25:
        return "Medium", "risk-medium"
    return "Low", "risk-low"


# Run all red-flag checks on the pasted text and return the risk score, level, and matched details.
def analyze_message(text):
    cleaned_text = normalize_text(text)

    if not cleaned_text:
        return {
            "score": 0,
            "risk_level": "Low",
            "badge_class": "risk-low",
            "total_categories_hit": 0,
            "findings": [],
        }

    check_functions = [
        check_money_requests,
        check_unrealistic_promises,
        check_pressure_and_urgency,
        check_suspicious_contact,
        check_sensitive_info,
        check_poor_writing,
        check_unsolicited_offers,
    ]

    findings = []
    raw_score = 0

    for check_fn in check_functions:
        finding = check_fn(cleaned_text)
        if finding is not None:
            findings.append(finding)
            raw_score += finding["weight"]

    # Cap the final score at 100 so it stays on a clear 0-100 scale.
    final_score = min(raw_score, 100)
    risk_level, badge_class = calculate_risk_level(final_score)

    return {
        "score": final_score,
        "risk_level": risk_level,
        "badge_class": badge_class,
        "total_categories_hit": len(findings),
        "findings": findings,
    }
