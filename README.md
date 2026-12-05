# TrustGrid (by Fatima)

A simple, transparent web application built with **Python** and **Flask** to help students and job seekers spot common warning signs in suspicious scholarship and job messages. (*Paste an offer. Spot the red flags. Stay safe.*)

> **Disclaimer:** This is an educational awareness tool, not a final verdict. It highlights possible red flags in text, cannot confirm whether an offer is genuine, and is never 100% accurate. Always verify offers directly through an organisation's official website.

---

## Why This Project Was Built

Students and job seekers with limited resources are often the primary targets of fake scholarship agents, advance-fee schemes, "guaranteed visa" promises, and WhatsApp job scams. Many victims lose money they cannot afford to lose because urgent messages pressure them into paying before checking.

This project was built by a Computer Science applicant to provide a calm, free, easy-to-understand tool where anyone can paste a suspicious email, SMS, or WhatsApp message and immediately see *why* certain phrases are warning signs.

---

## How It Works

The app uses a **rule-based Python analyzer** (`analyzer.py`) paired with a single dictionary of rules (`rules.py`) — with no external APIs and no black-box machine learning.

It scans pasted text for **7 red-flag categories** in both **English** and common **Roman Urdu / Hinglish** phrases (such as *"paise bhejein"*, *"fee jama karwayein"*, *"pakki job"*, and *"visa guaranteed"*):

| Category | Weight | Examples of What It Looks For |
| --- | --- | --- |
| Money Requests | 30 | Processing fee, registration fee, JazzCash, Easypaisa, Western Union, *paise bhejein* |
| Unrealistic Promises | 25 | 100% selection, guaranteed visa, earn lakhs from home, *pakki job* |
| Requests for Sensitive Information | 20 | Passport copy, CNIC, bank details, password, OTP |
| Pressure and Urgency | 15 | Today only, last chance, reply within 24 hours, *aakhri mauqa* |
| Suspicious Contact Details | 15 | Free emails (Gmail/Yahoo/Hotmail), WhatsApp/Telegram requests, mobile numbers |
| Unsolicited Offers | 15 | "You have been selected" without applying, *bina apply kiye* |
| Poor Writing Quality | 10 | Excessive ALL CAPS, repeated `!!`, common spelling errors |

The weights of matched categories are added together and capped at **100**:
- **0–24:** Low Risk
- **25–54:** Medium Risk
- **55–100:** High Risk

### Privacy Guarantee
Pasted messages are processed strictly in memory during the current request. Nothing is stored in a database, saved to disk, logged, or sent to any external service.

---

## Project Structure

```text
.
├── app.py                  # Flask routes and example messages
├── analyzer.py             # Small, separate functions for each red-flag check
├── rules.py                # One dictionary holding all keywords, weights, and explanations
├── resources.py            # Placeholder list of free learning resources to customize
├── requirements.txt        # Python dependencies (Flask)
├── vercel.json             # Vercel Python deployment configuration
├── static/
│   └── style.css           # Accessible, responsive stylesheet
├── templates/
│   ├── base.html           # Shared layout, navigation, and footer
│   ├── index.html          # Home page with text box, examples, and privacy notice
│   ├── result.html         # Risk score, matched red flags, verification steps, resources
│   └── about.html          # Project motivation and limitations
└── tests/
    ├── __init__.py
    └── test_analyzer.py    # Unit tests using Python's built-in unittest module
```

---

## How to Run Locally (Step by Step)

Make sure **Python 3.10+** is installed on your computer.

### 1. Open a terminal in the project folder
```bash
cd path/to/website
```

### 2. Create and activate a virtual environment

**On Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Start the Flask app
```bash
python app.py
```

### 5. Open the app in your browser
Visit:
```text
http://127.0.0.1:5000
```

---

## How to Run the Tests

This project uses Python's built-in `unittest` module, so no extra test packages are required:

```bash
python -m unittest discover -s tests -v
```

---

## How to Deploy on Vercel

This repository is ready for Vercel's Python runtime (`app.py` exposes the Flask `app` object, `requirements.txt` lists Flask, and `vercel.json` routes requests to `app.py`).

1. Push this project folder to a GitHub, GitLab, or Bitbucket repository.
2. Sign in to [Vercel](https://vercel.com/) and click **Add New... -> Project**.
3. Import your repository and click **Deploy** (Vercel reads `requirements.txt` and `vercel.json` automatically).

Or deploy from your terminal with the Vercel CLI:
```bash
npm install -g vercel
vercel
```

---

## Limitations

- **Pattern-based only:** Scammers constantly change their wording; a message that scores **Low** can still be a scam.
- **Possible false alarms:** Genuine emails that happen to mention words like *"immediately"* or *"application fee"* can trigger a match.
- **No live verification:** The app does not visit websites, check domain registration dates, or verify phone numbers.
- **Never 100% accurate:** Always confirm offers independently using official university or company websites.

---

## Ideas for Future Improvements

1. **Small Machine Learning Classifier:** Train a lightweight text classifier (such as TF-IDF + Logistic Regression) on real labeled scam and legitimate messages to complement the rule-based score.
2. **More Languages & Scripts:** Support Urdu script (`اردو`), Hindi (`हिन्दी`), Bengali, and Arabic phrases alongside English and Roman Urdu.
3. **Domain & Link Education Helper:** Highlight suspicious lookalike URLs (for example `scholarship-uk-apply.xyz` vs `.ac.uk` or `.edu`) and explain how to inspect domain endings safely.
4. **Negation Awareness:** Handle phrases like *"we never charge a processing fee"* so genuine safety warnings inside real emails do not add false risk points.
