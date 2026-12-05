"""
rules.py

This file stores all the red-flag categories, keywords, weights, and plain-language
explanations in one easy-to-edit dictionary called RED_FLAG_RULES.

To add a new keyword or adjust how many points a category adds to the risk score,
edit the dictionary below without changing any detection code in analyzer.py.
"""

# Every category has:
# - label: A short name shown to the user on the results page
# - weight: How many points this category adds to the risk score (0-100 scale)
# - explanation: One plain-language sentence explaining why this is a warning sign
# - keywords: Words or phrases to look for (in lowercase; supports English and Roman Urdu / Hinglish)
RED_FLAG_RULES = {
    "money_requests": {
        "label": "Money Requests",
        "weight": 30,
        "explanation": (
            "Genuine scholarships and employers almost never ask applicants to pay a fee "
            "or send money before starting."
        ),
        "keywords": [
            "processing fee",
            "registration fee",
            "advance payment",
            "advance fee",
            "application fee",
            "security deposit",
            "verification fee",
            "visa fee",
            "training fee",
            "send money",
            "transfer money",
            "bank transfer",
            "wire transfer",
            "western union",
            "moneygram",
            "jazzcash",
            "jazz cash",
            "easypaisa",
            "easy paisa",
            "bank account",
            "account number",
            "iban",
            "pay first",
            "deposit fee",
            # Roman Urdu / Hinglish phrases
            "paise bhejein",
            "paisay bhejain",
            "paise jama",
            "fee jama karwayein",
            "fees jama karwayein",
            "fee jama karein",
            "advance jama",
            "kharcha bhejein",
            "paisa bhejo",
            "fee bhejein",
        ],
    },
    "unrealistic_promises": {
        "label": "Unrealistic Promises",
        "weight": 25,
        "explanation": (
            "No real scholarship or job can guarantee selection, a visa, or huge income "
            "without a proper application and review process."
        ),
        "keywords": [
            "100% selection",
            "100% guaranteed",
            "guaranteed visa",
            "visa guaranteed",
            "guaranteed scholarship",
            "scholarship guaranteed",
            "guaranteed job",
            "job guaranteed",
            "no interview",
            "no test required",
            "without interview",
            "earn lakhs",
            "lakhs from home",
            "earn from home",
            "rich quick",
            "double your money",
            "fully funded guaranteed",
            # Roman Urdu / Hinglish phrases
            "pakki job",
            "pakka visa",
            "100% pakka",
            "bina interview",
            "ghar baithe kamayein",
            "ghar baithe lakhon",
            "lakhon kamayein",
            "yaqeeni visa",
            "yaqeeni job",
        ],
    },
    "pressure_and_urgency": {
        "label": "Pressure and Urgency",
        "weight": 15,
        "explanation": (
            "Scammers create artificial urgency so you rush into paying or replying before "
            "checking with a trusted person or the official organisation."
        ),
        "keywords": [
            "today only",
            "only today",
            "last chance",
            "final chance",
            "reply within 24 hours",
            "within 24 hours",
            "24 hours only",
            "act now",
            "urgent reply",
            "immediately",
            "offer expires",
            "expires today",
            "limited seats",
            "hurry up",
            "don't miss",
            "do not miss",
            "last date today",
            # Roman Urdu / Hinglish phrases
            "aaj hi",
            "abhi reply karein",
            "foran rabta karein",
            "aakhri mauqa",
            "akhri moqa",
            "jaldi karein",
            "sirf aaj",
            "waqt kam hai",
        ],
    },
    "suspicious_contact": {
        "label": "Suspicious Contact Details",
        "weight": 15,
        "explanation": (
            "Official universities and employers usually communicate through their own website "
            "or official domain email rather than free email accounts, WhatsApp, or Telegram."
        ),
        "keywords": [
            "contact on whatsapp",
            "whatsapp me",
            "message on whatsapp",
            "reply on whatsapp",
            "join whatsapp",
            "whatsapp number",
            "wa.me/",
            "contact on telegram",
            "telegram me",
            "message on telegram",
            "join telegram",
            "t.me/",
            "dm on whatsapp",
            "personal number",
            # Roman Urdu / Hinglish phrases
            "whatsapp par rabta",
            "whatsapp par message",
            "whatsapp karein",
            "telegram par rabta",
            "telegram par message",
            "is number par call",
        ],
        # Free email domains checked alongside official-looking offers
        "free_email_domains": [
            "gmail.com",
            "yahoo.com",
            "hotmail.com",
            "outlook.com",
            "live.com",
            "ymail.com",
            "aol.com",
        ],
    },
    "sensitive_info": {
        "label": "Requests for Sensitive Information",
        "weight": 20,
        "explanation": (
            "Never share identity documents, bank details, passwords, or one-time codes (OTPs) "
            "before confirming the offer through an official portal."
        ),
        "keywords": [
            "passport copy",
            "copy of passport",
            "send passport",
            "scan of passport",
            "cnic",
            "id card copy",
            "national id",
            "aadhaar",
            "pan card",
            "bank details",
            "bank account details",
            "atm pin",
            "credit card",
            "debit card",
            "cvv",
            "password",
            "otp",
            "one time password",
            "verification code",
            "pin code",
            # Roman Urdu / Hinglish phrases
            "cnic ki copy",
            "cnic ki tasveer",
            "passport ki copy",
            "bank details bhejein",
            "otp batayein",
            "otp bhejein",
            "password batayein",
            "shanakhti card",
        ],
    },
    "poor_writing": {
        "label": "Poor Writing Quality",
        "weight": 10,
        "explanation": (
            "Legitimate organisations proofread official messages, while scam texts often "
            "contain repeated exclamation marks, excessive capital letters, or spelling errors."
        ),
        # Common misspellings found in fake scholarship and job messages
        "keywords": [
            "congratualtions",
            "congradulations",
            "scolarship",
            "scholership",
            "gurenteed",
            "guarenteed",
            "guaranted",
            "recieve",
            "offical",
            "urgant",
            "immediatly",
            "procesing",
            "regestration",
            "opportunty",
            "varification",
            "govrnment",
            "compny",
            "salry",
            "intervew",
            "documnts",
            "selcted",
            "immidiate",
            "benifit",
            "requried",
        ],
    },
    "unsolicited_offers": {
        "label": "Unsolicited Offers",
        "weight": 15,
        "explanation": (
            "Real scholarships and jobs rarely tell you that you were selected if you never "
            "submitted an application."
        ),
        "keywords": [
            "you have been selected",
            "you are selected",
            "you have won",
            "selected without applying",
            "chosen for a scholarship",
            "selected for a scholarship",
            "selected for the job",
            "congratulations you have been",
            "lucky winner",
            "your email was selected",
            "your number was selected",
            "selected from database",
            # Roman Urdu / Hinglish phrases
            "aap select ho gaye",
            "aapko select kiya gaya",
            "aapka naam chuna gaya",
            "bina apply kiye",
            "baghair apply kiye",
            "aap khushqismat",
            "mubarak ho aap select",
        ],
    },
}
