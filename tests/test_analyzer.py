"""
tests/test_analyzer.py

Simple unit tests for analyzer.py using Python's built-in unittest module.
Covers all seven red-flag categories, Roman Urdu / Hinglish phrases,
clean messages, score capping, and empty input.
"""

import os
import sys
import unittest

# Allow importing analyzer.py from the project root folder.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from analyzer import analyze_message


class TestScamAnalyzer(unittest.TestCase):

    # Verify that a polite, genuine-looking university email scores Low with zero red flags.
    def test_clean_message_scores_low(self):
        message = (
            "Dear Applicant, thank you for submitting your application to the "
            "Undergraduate Merit Scholarship. Shortlisted candidates will be notified "
            "through our official portal next month. Contact admissions@stateuniversity.edu."
        )
        result = analyze_message(message)
        self.assertEqual(result["risk_level"], "Low")
        self.assertEqual(result["score"], 0)
        self.assertEqual(result["findings"], [])

    # Verify that English and Roman Urdu money request phrases trigger the money_requests category.
    def test_money_requests_category(self):
        message = (
            "Please pay the processing fee via JazzCash or paise bhejein so we can "
            "confirm your seat. Fee jama karwayein soon."
        )
        result = analyze_message(message)
        category_ids = [item["category_id"] for item in result["findings"]]
        self.assertIn("money_requests", category_ids)

    # Verify that unrealistic promises in English and Roman Urdu are detected.
    def test_unrealistic_promises_category(self):
        message = (
            "We offer 100% selection and a pakki job abroad with visa guaranteed and "
            "earn lakhs from home."
        )
        result = analyze_message(message)
        category_ids = [item["category_id"] for item in result["findings"]]
        self.assertIn("unrealistic_promises", category_ids)

    # Verify that urgency and pressure tactics are detected.
    def test_pressure_and_urgency_category(self):
        message = "This offer is for today only. Reply within 24 hours, aakhri mauqa!"
        result = analyze_message(message)
        category_ids = [item["category_id"] for item in result["findings"]]
        self.assertIn("pressure_and_urgency", category_ids)

    # Verify that free email domains, WhatsApp/Telegram prompts, and mobile numbers are flagged.
    def test_suspicious_contact_category(self):
        message = (
            "Contact our director on WhatsApp at +92 300 1234567 or email "
            "scholarship.office99@gmail.com to continue."
        )
        result = analyze_message(message)
        category_ids = [item["category_id"] for item in result["findings"]]
        self.assertIn("suspicious_contact", category_ids)

    # Verify that requests for sensitive personal documents, bank info, or OTPs are detected.
    def test_sensitive_info_category(self):
        message = "Send your passport copy, CNIC, bank details, and OTP code right away."
        result = analyze_message(message)
        category_ids = [item["category_id"] for item in result["findings"]]
        self.assertIn("sensitive_info", category_ids)

    # Verify that repeated exclamation marks, excessive ALL CAPS, and misspellings are detected.
    def test_poor_writing_category(self):
        message = "CONGRATUALTIONS URGANT OFFICAL SCOLARSHIP OFFER!! APPLY NOW!!"
        result = analyze_message(message)
        category_ids = [item["category_id"] for item in result["findings"]]
        self.assertIn("poor_writing", category_ids)

    # Verify that unsolicited selection claims are detected in English and Roman Urdu.
    def test_unsolicited_offers_category(self):
        message = "You have been selected for an international grant bina apply kiye!"
        result = analyze_message(message)
        category_ids = [item["category_id"] for item in result["findings"]]
        self.assertIn("unsolicited_offers", category_ids)

    # Verify that triggering many categories caps the score at 100 and yields High risk.
    def test_combined_scam_caps_at_100_and_scores_high(self):
        message = (
            "CONGRATUALTIONS!! YOU HAVE BEEN SELECTED FOR A GUARANTEED SCHOLARSHIP!! "
            "Send processing fee via JazzCash today only, reply within 24 hours on WhatsApp "
            "+92 300 1234567 or offer@gmail.com with passport copy, CNIC, and OTP."
        )
        result = analyze_message(message)
        self.assertEqual(result["score"], 100)
        self.assertEqual(result["risk_level"], "High")

    # Verify that empty or whitespace-only text does not crash and returns a safe score of 0.
    def test_empty_message_returns_zero(self):
        result = analyze_message("   ")
        self.assertEqual(result["score"], 0)
        self.assertEqual(result["risk_level"], "Low")
        self.assertEqual(result["findings"], [])


if __name__ == "__main__":
    unittest.main()
