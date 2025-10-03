from email.header import decode_header

def decode_mime_words(s):
    decoded_parts = decode_header(s)
    subject = ""
    for part, encoding in decoded_parts:
        if isinstance(part, bytes):
            subject += part.decode(encoding or "utf-8", errors="ignore")
        else:
            subject += part
    return subject