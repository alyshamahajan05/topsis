from flask import Flask, render_template, request
import os
import re
import smtplib
from email.message import EmailMessage
from topsis import topsis
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_APP_PASSWORD = os.getenv("EMAIL_APP_PASSWORD")

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

EMAIL_REGEX = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        file = request.files["file"]
        weights = request.form["weights"]
        impacts = request.form["impacts"]
        email = request.form["email"]

        # ---------- VALIDATIONS ----------
        w = weights.split(",")
        i = impacts.split(",")

        if len(w) != len(i):
            return "Error: Number of weights must equal number of impacts"

        for x in i:
            if x not in ["+", "-"]:
                return "Error: Impacts must be + or -"

        if not re.match(EMAIL_REGEX, email):
            return "Error: Invalid email format"

        input_path = os.path.join(UPLOAD_FOLDER, file.filename)
        output_path = os.path.join(RESULT_FOLDER, "result.csv")

        file.save(input_path)

        try:
            topsis(input_path, weights, impacts, output_path)
        except Exception as e:
            return str(e)

        # ---------- EMAIL ----------
        msg = EmailMessage()
        msg["Subject"] = "TOPSIS Result"
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = email
        msg.set_content("Please find attached TOPSIS result file.")

        with open(output_path, "rb") as f:
            msg.add_attachment(
                f.read(),
                maintype="application",
                subtype="octet-stream",
                filename="result.csv"
            )

        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(EMAIL_ADDRESS, EMAIL_APP_PASSWORD)
                server.send_message(msg)
        except Exception as e:
            return f"Email error: {str(e)}"

        return "Result sent to your email successfully!"

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
