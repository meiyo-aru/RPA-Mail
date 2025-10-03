import imaplib
import email
import os
from dotenv import load_dotenv
from src.auxs import decode_mime_words

# Load .env variables
load_dotenv()

# Acess config
IMAP_SERVER = "imap.gmail.com"
EMAIL_USER = f"{os.getenv('MAIL')}"
EMAIL_PASS = f"{os.getenv('PASS')}"

# Connect inbox
mail = imaplib.IMAP4_SSL(IMAP_SERVER)
mail.login(EMAIL_USER, EMAIL_PASS)
mail.select("inbox")

# Procura e-mails com assunto específico
status, messages = mail.search(None, 'SUBJECT "teste"')

if status == "OK" and messages and messages[0]:
    emails_ids = messages[0].split()

    for e_id in emails_ids:
        status, msg_data = mail.fetch(e_id, "(RFC822)")
        
        if status == "OK" and msg_data and isinstance(msg_data[0], tuple):
            raw_email: bytes = msg_data[0][1]
            msg = email.message_from_bytes(raw_email)

            remetente = decode_mime_words(msg["From"])
            assunto = decode_mime_words(msg["Subject"])

            print(f"📩 Email de: {remetente} | Assunto: {assunto}")
else:
    print("Nenhum e-mail encontrado com esse assunto.")
