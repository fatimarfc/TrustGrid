"""
app.py

Main Flask application for the Scholarship & Job Scam Checker.
Privacy note: Pasted messages are processed only in memory during a single request
and are never saved to a database, file, session, or log.
"""

from flask import Flask, redirect, render_template, request, url_for
from analyzer import analyze_message
from resources import FREE_RESOURCES

app = Flask(__name__)

# Three sample messages for the "Try an example" buttons on the home page.
EXAMPLE_MESSAGES = {
    "scholarship_scam": (
        "CONGRATULATIONS!! You have been selected for a 100% guaranteed scholarship in Europe!! "
        "No interview is needed. Send your passport copy, CNIC, and processing fee of Rs. 8,500 "
        "via JazzCash today only, ya WhatsApp par rabta karein (+92 300 1234567). "
        "Fee jama karwayein within 24 hours warna yeh last chance miss ho jaye ga. "
        "Contact: scholarship.board2026@gmail.com"
    ),
    "job_scam": (
        "Urgent Hiring!! Earn lakhs from home with our pakki job offer - visa guaranteed!! "
        "Reply within 24 hours on Telegram or WhatsApp (+92 321 9876543). "
        "No test required. Please share your bank details, OTP verification code, and "
        "registration fee so we can confirm your seat. Official HR: hr.globaljobs99@yahoo.com"
    ),
    "legitimate_offer": (
        "Dear Applicant,\n\n"
        "Thank you for submitting your application to the BrightFuture Undergraduate Scholarship "
        "Program. We have received your academic transcripts and recommendation letters.\n\n"
        "Our review committee is currently evaluating all applications. Shortlisted applicants "
        "will be notified through the official university portal by 15 May, and interviews will "
        "be scheduled separately.\n\n"
        "If you have any questions, please visit the Admissions section on our official website "
        "or email scholarships@stateuniversity.edu.\n\n"
        "Best regards,\n"
        "Office of Financial Aid"
    ),
}


# Render the home page containing the text box, example buttons, and privacy notice.
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html", examples=EXAMPLE_MESSAGES, error_message=None)


# Analyze the submitted offer text in memory and render the results page.
@app.route("/check", methods=["GET", "POST"])
def check_offer():
    if request.method == "GET":
        return redirect(url_for("home"))

    offer_text = request.form.get("offer_text", "")

    if not offer_text.strip():
        return render_template(
            "index.html",
            examples=EXAMPLE_MESSAGES,
            error_message="Please paste a scholarship or job message before clicking Check this offer.",
        )

    # Analyze in memory without storing, logging, or sending the text anywhere.
    result = analyze_message(offer_text)

    return render_template(
        "result.html",
        result=result,
        offer_text=offer_text,
        resources=FREE_RESOURCES,
    )


# Render the About This Project page explaining the motivation and limitations.
@app.route("/about", methods=["GET"])
def about():
    return render_template("about.html")


# Start the Flask development server when running app.py directly.
if __name__ == "__main__":
    app.run(debug=True)
