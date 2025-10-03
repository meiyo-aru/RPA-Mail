import imaplib
import email
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

# Load .env variables
load_dotenv()

# Acess config
IMAP_SERVER = "imap.gmail.com"
SMTP_SERVER = "smtp.gmail.com"
EMAIL_USER = f"{os.getenv('MAIL')}"
EMAIL_PASS = f"{os.getenv('PASS')}"

# Connect inbox
mail = imaplib.IMAP4_SSL(IMAP_SERVER)
mail.login(EMAIL_USER, EMAIL_PASS)
mail.select("inbox")

# Procura e-mails com assunto específico
status, messages = mail.search(None, 'SUBJECT "teste"')
emails_ids = messages[0].split()

for e_id in emails_ids:
    status, msg_data = mail.fetch(e_id, "(RFC822)")
    raw_email = msg_data[0][1]
    msg = email.message_from_bytes(raw_email)

    remetente = msg["From"]
    assunto = msg["Subject"]

    print(f"📩 Email de: {remetente} | Assunto: {assunto}")

