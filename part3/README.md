# Part 3: TOPSIS Web Application

Flask web application for TOPSIS analysis with file upload and email delivery of results.

## Contents

- `app.py` — Flask app, validation, email logic
- `topsis.py` — TOPSIS implementation
- `templates/index.html` — Web form UI
- `requirements.txt` — Dependencies
- `.env` — Email credentials (create manually)

## Prerequisites

- Python 3.x
- Gmail account with App Password

## Setup

1. **Install dependencies:**

```bash
cd part3
pip install -r requirements.txt
```

2. **Create `.env` file:**

```
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_APP_PASSWORD=your_16_char_app_password
```

**Gmail App Password:** Google Account → Security → 2-Step Verification → App passwords

## Running

```bash
python app.py
```

Open **http://127.0.0.1:5000**

## Web Form

| Field | Description |
|-------|-------------|
| Upload Input File | CSV or Excel (.xlsx) |
| Weights | Comma-separated (e.g., `1,1,1,1,1`) |
| Impacts | `+` or `-` per criterion |
| Email Address | Where to receive result |

Click **Calculate & Send Result** — the result CSV will be emailed to you.

## Flow

1. User uploads file and enters weights, impacts, email
2. File saved to `uploads/`
3. TOPSIS runs; result saved to `results/result.csv`
4. Email sent via Gmail SMTP with CSV attached
5. Success message displayed

## Dependencies

- flask
- pandas
- numpy
- openpyxl
- python-dotenv
