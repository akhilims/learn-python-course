from email.message import EmailMessage
note = EmailMessage()
note["Subject"] = "Tea at four"
print(note["Subject"])
